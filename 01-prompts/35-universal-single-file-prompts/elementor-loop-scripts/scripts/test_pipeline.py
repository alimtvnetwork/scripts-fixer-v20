"""Unit tests covering dual-auth SQLite repository, enum utils, schema builders, CLI, pipeline steps, and safeguards."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from scripts.app_errors import ErrorCodeType
from scripts.cli_dispatcher import main as cli_main
from scripts.core_constants import CssConstants, DiffConstants, EncodingConstants
from scripts.core_enums import (
    AuthMethodType,
    ElementorKeyType,
    ElementorWidgetType,
    ExitCodeType,
    LoginPreferenceType,
    PipelineKeyType,
    PostKindType,
    SiteRoleType,
    VaultActionType,
    VaultPayloadKeyType,
    ViewportCategoryType,
)
from scripts.elementor_component_modifier import ElementorAstModifier
from scripts.elementor_schema import build_button, build_container, build_heading
from scripts.page_css_manager import ScopedCssBuilder
from scripts.pipeline_engine import FileSystemCache, PipelineWrapper
from scripts.rsa_credential_vault import SiteProfileRecord, SqliteCredentialRepository, dispatch_vault_action
from scripts.transform_protocol import TransformContext
from scripts.transformations.color_token_grouping import ColorTokenGroupingTransform
from scripts.transformations.header_menu_alignment import HeaderMenuAlignmentTransform
from scripts.transformations.hero_layout_parity import HeroLayoutParityTransform
from scripts.wp_client import ReadOnlySiteClient, WpSiteConfig, build_client_from_vault


class TestPipelineDualAuthAndSafeguards(unittest.TestCase):
    """Verify dual App Password & User Password storage, enum utils, schema builders, pipeline plugins, and safeguards."""

    def test_enum_utilities_and_error_result(self) -> None:
        self.assertTrue(AuthMethodType.is_valid(AuthMethodType.APPLICATION_PASSWORD.value))
        self.assertTrue(AuthMethodType.is_valid(AuthMethodType.USER_PASSWORD.value))
        self.assertFalse(AuthMethodType.is_valid("invalid_mode"))
        self.assertEqual(LoginPreferenceType.BOTH.to_string(), LoginPreferenceType.BOTH.value)
        self.assertEqual(AuthMethodType.all_values(), (AuthMethodType.APPLICATION_PASSWORD.value, AuthMethodType.USER_PASSWORD.value))
        bad = AuthMethodType.try_parse("unknown")
        self.assertTrue(bad.is_failure)
        self.assertEqual(bad.error.code, ErrorCodeType.INVALID_ENUM)

    def _seed_dual_auth_repo(self, tmp: str) -> SqliteCredentialRepository:
        repo = SqliteCredentialRepository(Path(tmp) / "config.db", Path(tmp) / "rsa.pem", is_test_mode=True)
        profile = SiteProfileRecord("client-a", "https://base.our-site.com", "https://el.our-site.com", LoginPreferenceType.BOTH)
        self.assertTrue(dispatch_vault_action(repo, VaultActionType.SAVE_PROFILE, {VaultPayloadKeyType.PROFILE.value: profile}).is_success)
        self.assertTrue(repo.upsert_credential("client-a", SiteRoleType.ELEMENTOR, AuthMethodType.APPLICATION_PASSWORD, "rest-bot", "abcd 1234 efgh").is_success)
        self.assertTrue(repo.upsert_credential("client-a", SiteRoleType.ELEMENTOR, AuthMethodType.USER_PASSWORD, "admin-human", "MyStrongUserPass!").is_success)

        return repo

    def test_sqlite_repository_stores_both_app_and_user_credentials(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = self._seed_dual_auth_repo(tmp)
            self.assertEqual(repo.find_credential("client-a", SiteRoleType.ELEMENTOR, AuthMethodType.APPLICATION_PASSWORD).value, ("rest-bot", "abcd 1234 efgh"))
            self.assertEqual(repo.find_credential("client-a", SiteRoleType.ELEMENTOR, AuthMethodType.USER_PASSWORD).value, ("admin-human", "MyStrongUserPass!"))
            rest_client = build_client_from_vault(repo, SiteRoleType.ELEMENTOR, "client-a").value
            self.assertEqual(rest_client.cfg.auth_method, AuthMethodType.APPLICATION_PASSWORD)
            user_client = build_client_from_vault(repo, SiteRoleType.ELEMENTOR, "client-a", override_method=AuthMethodType.USER_PASSWORD).value
            self.assertEqual(user_client.cfg.auth_method, AuthMethodType.USER_PASSWORD)
            self.assertEqual(user_client.cfg.username, "admin-human")

    def test_read_only_base_site_blocks_writes(self) -> None:
        cfg = WpSiteConfig("https://base.example.org", "user", "token", site_role=SiteRoleType.BASE, is_read_only=True)
        res = ReadOnlySiteClient(cfg).post_json("wp-json/wp/v2/pages", {"title": "Blocked"})
        self.assertTrue(res.is_failure)
        self.assertEqual(res.error.code, ErrorCodeType.READ_ONLY_VIOLATION)

    def test_scoped_css_builder_rejects_important(self) -> None:
        bad = ScopedCssBuilder.add_scoped_rules("", "body.home .btn", {"color": "red !important"})
        self.assertTrue(bad.is_failure)
        self.assertEqual(bad.error.code, ErrorCodeType.CSS_IMPORTANT_FORBIDDEN)
        good = ScopedCssBuilder.add_scoped_rules("", "body.home .btn", {CssConstants.PROP_TEXT_TRANSFORM: CssConstants.VAL_NONE}, color_token=CssConstants.TOKEN_CTA_BUTTON)
        self.assertTrue(good.is_success)
        self.assertIn(CssConstants.TOKEN_CTA_BUTTON, good.value)

    def _build_sample_hero_and_ctx(self, cache: FileSystemCache) -> tuple[dict, TransformContext]:
        hero = build_container("hero-section", "hero-wrap", "", [
            build_heading("Welcome", "h1", "hero-title", "hero-h1"),
            build_button("Learn More", "/about", "primary", "hero-cta", "hero-btn"),
        ])
        ctx = TransformContext(
            site_url="https://elementor.example.org", page_id=42, page_slug="home", cache=cache,
            is_homepage=True, params={PipelineKeyType.HERO_ELEMENT_ID.value: "hero-section", PipelineKeyType.HERO_PATCH.value: {ElementorKeyType.FLEX_GAP.value: {ElementorKeyType.SIZE.value: 24}}},
        )

        return hero, ctx

    def test_pipeline_and_elementor_schema_builders(self) -> None:
        cache = FileSystemCache()
        pipe_res = PipelineWrapper.from_json(_ROOT / "pipeline.json", cache)
        self.assertTrue(pipe_res.is_success)
        hero, ctx = self._build_sample_hero_and_ctx(cache)
        self.assertEqual(hero[ElementorKeyType.ELEMENTS.value][0][ElementorKeyType.WIDGET_TYPE.value], ElementorWidgetType.HEADING.value)
        exec_res = pipe_res.value.execute(ctx, [hero], "")
        self.assertTrue(exec_res.is_success)
        self.assertEqual(exec_res.value[PipelineKeyType.AST.value][0][ElementorKeyType.SETTINGS.value][ElementorKeyType.FLEX_GAP.value][ElementorKeyType.SIZE.value], 24)
        self.assertIn(f"{CssConstants.PROP_TEXT_TRANSFORM}: {CssConstants.VAL_NONE};", exec_res.value[PipelineKeyType.CSS.value])
        self.assertIn(CssConstants.VAL_MENU_WIDTH, exec_res.value[PipelineKeyType.CSS.value])

    def test_cli_dispatcher_pipeline_command(self) -> None:
        exit_code = cli_main(["pipeline", "--config", str(_ROOT / "pipeline.json"), "--page-id", "42"])
        self.assertEqual(exit_code, ExitCodeType.SUCCESS.value)

    def test_ast_modifier_and_constants(self) -> None:
        raw = json.dumps([build_container("c1", "cls", "", [])])
        patched = ElementorAstModifier.apply_ast_patch_json(raw, "c1", {ElementorKeyType.FLEX_DIRECTION.value: CssConstants.DEFAULT_FLEX_DIRECTION})
        self.assertTrue(patched.is_success)
        self.assertEqual(ViewportCategoryType.DESKTOP.value, "desktop")
        self.assertEqual(PostKindType.PAGES.value, "pages")
        self.assertEqual(CssConstants.FORBIDDEN_IMPORTANT, "!important")
        self.assertEqual(DiffConstants.PASS_TOLERANCE_PERCENT, 0.5)


if __name__ == "__main__":
    unittest.main()
