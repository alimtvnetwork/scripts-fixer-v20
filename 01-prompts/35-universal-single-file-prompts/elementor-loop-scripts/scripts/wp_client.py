"""Authorized WordPress client supporting both Application Password and User Password auth modes."""
from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Any
from urllib.parse import urlparse
import requests
from scripts.app_errors import AppError, ErrorCodeType, Result
from scripts.core_constants import EnvKeyConstants, LazyRegex, PathConstants, WpApiConstants
from scripts.core_enums import (
    AuthMethodType,
    EnvPrefixType,
    LoginPreferenceType,
    SiteRoleType,
    WpFieldType,
    WpLoginFormFieldType,
)
from scripts.rsa_credential_vault import ICredentialRepository


@dataclass(frozen=True)
class WpSiteConfig:
    """Connection settings and selected authentication mode for one of our websites."""

    base_url: str
    username: str
    secret: str
    site_role: SiteRoleType
    auth_method: AuthMethodType = AuthMethodType.APPLICATION_PASSWORD
    is_read_only: bool = True


class ReadOnlySiteClient:
    """HTTP client enforcing read-only access on our Base site and supporting dual auth modes."""

    def __init__(self, cfg: WpSiteConfig) -> None:
        self.cfg = cfg
        self.session = requests.Session()
        self.session.headers.update({
            WpApiConstants.HEADER_ACCEPT: WpApiConstants.ACCEPT_JSON,
            WpApiConstants.HEADER_USER_AGENT: WpApiConstants.USER_AGENT,
        })
        self._nonce: str = ""

    def authenticate(self) -> Result[bool]:
        """Configure authentication via exhaustive match over AuthMethodType."""
        match self.cfg.auth_method:
            case AuthMethodType.APPLICATION_PASSWORD:
                self.session.auth = (self.cfg.username, self.cfg.secret)
                return Result.ok(True)
            case AuthMethodType.USER_PASSWORD:
                return self._login_with_user_password()
            case _:
                return Result.fail(AppError(ErrorCodeType.INVALID_ACTION, f"Unsupported auth method: {self.cfg.auth_method}"))

    def _login_with_user_password(self) -> Result[bool]:
        """Authenticate authorized WordPress account via /wp-login.php cookie session & X-WP-Nonce."""
        base = self.cfg.base_url.rstrip("/")
        try:
            self.session.get(f"{base}/{WpApiConstants.WP_LOGIN_PATH}", timeout=WpApiConstants.TIMEOUT_SECONDS)
            self._submit_wp_login_form(base)
            return self._fetch_and_apply_nonce(base)
        except requests.RequestException as err:
            return Result.fail(AppError(ErrorCodeType.AUTH_FAILED, f"User password session login failed: {err}"))

    def _submit_wp_login_form(self, base: str) -> None:
        form_data = {
            WpLoginFormFieldType.LOG.value: self.cfg.username,
            WpLoginFormFieldType.PWD.value: self.cfg.secret,
            WpLoginFormFieldType.WP_SUBMIT.value: WpLoginFormFieldType.WP_SUBMIT_VALUE.value,
            WpLoginFormFieldType.REDIRECT_TO.value: f"{base}/{WpApiConstants.WP_ADMIN_PATH}",
            WpLoginFormFieldType.TEST_COOKIE.value: WpLoginFormFieldType.TEST_COOKIE_ON.value,
        }
        self.session.post(f"{base}/{WpApiConstants.WP_LOGIN_PATH}", data=form_data, allow_redirects=True, timeout=WpApiConstants.TIMEOUT_SECONDS)

    def _fetch_and_apply_nonce(self, base: str) -> Result[bool]:
        admin_resp = self.session.get(f"{base}/{WpApiConstants.WP_ADMIN_PATH}", timeout=WpApiConstants.TIMEOUT_SECONDS)
        match_nonce = LazyRegex.get(WpApiConstants.NONCE_PATTERN).search(admin_resp.text)
        if not match_nonce:
            return Result.fail(AppError(ErrorCodeType.AUTH_FAILED, "Could not obtain X-WP-Nonce from /wp-admin/."))

        self._nonce = match_nonce.group(1)
        self.session.headers.update({WpApiConstants.HEADER_NONCE: self._nonce})

        return Result.ok(True)

    def get_json(self, path: str, params: dict[str, Any] | None = None) -> Result[Any]:
        """Issue GET request against our website and wrap JSON in Result[Any]."""
        url = f"{self.cfg.base_url.rstrip('/')}/{path.lstrip('/')}"
        try:
            resp = self.session.get(url, params=params, timeout=WpApiConstants.TIMEOUT_SECONDS)
            resp.raise_for_status()
            return Result.ok(resp.json())
        except requests.RequestException as err:
            return Result.fail(AppError(ErrorCodeType.HTTP_ERROR, f"GET {url} failed: {err}"))

    def post_json(self, path: str, payload: dict[str, Any]) -> Result[Any]:
        """Issue POST request against our Elementor website unless read-only locked."""
        if self.cfg.is_read_only or self.cfg.site_role == SiteRoleType.BASE:
            host = urlparse(self.cfg.base_url).netloc
            return Result.fail(AppError(ErrorCodeType.READ_ONLY_VIOLATION, f"Blocked POST to read-only Base site: {host}"))

        url = f"{self.cfg.base_url.rstrip('/')}/{path.lstrip('/')}"
        try:
            resp = self.session.post(url, json=payload, timeout=WpApiConstants.TIMEOUT_SECONDS)
            resp.raise_for_status()
            return Result.ok(resp.json())
        except requests.RequestException as err:
            return Result.fail(AppError(ErrorCodeType.HTTP_ERROR, f"POST {url} failed: {err}"))

    def delete_resource(self, path: str) -> Result[bool]:
        """Delete stale draft clone on our Elementor website unless read-only locked."""
        if self.cfg.is_read_only or self.cfg.site_role == SiteRoleType.BASE:
            return Result.fail(AppError(ErrorCodeType.READ_ONLY_VIOLATION, "Blocked DELETE on read-only Base site."))

        url = f"{self.cfg.base_url.rstrip('/')}/{path.lstrip('/')}"
        try:
            resp = self.session.delete(url, timeout=WpApiConstants.TIMEOUT_SECONDS)
            resp.raise_for_status()
            return Result.ok(True)
        except requests.RequestException as err:
            return Result.fail(AppError(ErrorCodeType.HTTP_ERROR, f"DELETE {url} failed: {err}"))


def verify_admin_access(client: ReadOnlySiteClient) -> Result[dict[str, Any]]:
    """Verify REST credentials authenticate cleanly as WordPress administrator."""
    auth_res = client.authenticate()
    if auth_res.is_failure:
        return Result.fail(auth_res.error)

    user_res = client.get_json(WpApiConstants.USERS_ME_PATH, params={WpFieldType.CONTEXT.value: WpFieldType.CONTEXT_EDIT.value})
    if user_res.is_failure:
        return Result.fail(user_res.error)

    user = user_res.value
    if WpFieldType.ROLE_ADMIN.value not in user.get(WpFieldType.ROLES.value, []):
        return Result.fail(AppError(ErrorCodeType.ADMIN_ROLE_MISSING, "Authenticated user is not an administrator."))

    return Result.ok(user)


def select_auth_method_for_rest(pref: LoginPreferenceType) -> AuthMethodType:
    """Resolve active REST authentication method from operator's saved LoginPreferenceType."""
    match pref:
        case LoginPreferenceType.USER_PASSWORD:
            return AuthMethodType.USER_PASSWORD
        case LoginPreferenceType.APPLICATION_PASSWORD | LoginPreferenceType.BOTH:
            return AuthMethodType.APPLICATION_PASSWORD


def build_client_from_vault(
    repo: ICredentialRepository, role: SiteRoleType, profile_slug: str = PathConstants.DEFAULT_PROFILE_SLUG, override_method: AuthMethodType | None = None
) -> Result[ReadOnlySiteClient]:
    """Load profile & encrypted secret from SQLite repository and build client cleanly."""
    prof_res = repo.find_profile(profile_slug)
    if prof_res.is_failure:
        return Result.fail(prof_res.error)

    chosen_method = override_method or select_auth_method_for_rest(prof_res.value.preferred_auth_method)
    cred_res = repo.find_credential(profile_slug, role, chosen_method)
    if cred_res.is_failure:
        return Result.fail(cred_res.error)

    site_url = prof_res.value.base_url if role == SiteRoleType.BASE else prof_res.value.elementor_url
    return Result.ok(ReadOnlySiteClient(WpSiteConfig(site_url, cred_res.value[0], cred_res.value[1], role, chosen_method, role == SiteRoleType.BASE)))


def load_site_config_from_env(prefix: EnvPrefixType, site_role: SiteRoleType) -> Result[WpSiteConfig]:
    """Load credentials from env vars using optional <PREFIX>_AUTH_METHOD override."""
    raw_method = os.environ.get(f"{prefix.value}{EnvKeyConstants.SUFFIX_AUTH_METHOD}", AuthMethodType.APPLICATION_PASSWORD.value)
    method_res = AuthMethodType.try_parse(raw_method)
    if method_res.is_failure:
        return Result.fail(method_res.error)

    suffix = EnvKeyConstants.SUFFIX_APP_PASS if method_res.value == AuthMethodType.APPLICATION_PASSWORD else EnvKeyConstants.SUFFIX_USER_PASS
    secret = os.environ.get(f"{prefix.value}{suffix}") or os.environ.get(f"{prefix.value}{EnvKeyConstants.SUFFIX_APP_PASS}", "")
    url, user = os.environ.get(f"{prefix.value}{EnvKeyConstants.SUFFIX_URL}", ""), os.environ.get(f"{prefix.value}{EnvKeyConstants.SUFFIX_USER}", "")
    if not (url and user and secret):
        return Result.fail(AppError(ErrorCodeType.AUTH_FAILED, f"Missing {prefix.value} env credentials for {method_res.value.value}."))

    return Result.ok(WpSiteConfig(url, user, secret, site_role, method_res.value, site_role == SiteRoleType.BASE))
