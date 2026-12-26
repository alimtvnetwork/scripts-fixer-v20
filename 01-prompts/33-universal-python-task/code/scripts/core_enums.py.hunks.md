# AI Merge Hunk Packet: `core_enums.py`

Preserve target-specific lines and incorporate upstream GitMap rules.

## Upstream Lines Absent Locally
```diff
+         return cls.parse(raw_value).is_safe
+         norm = raw_value.strip().lower()
+         compact = norm.replace("_", "").replace("-", "")
+             item_compact = item.value.replace("_", "").replace("-", "")
+             is_match = item.value == norm or item_compact == compact
+             if is_match:
+         return Result.fail(AppError("VALIDATION_ERROR", err_msg, "parse", {"raw": raw_value}))
+     BROWSER_ERROR = "BROWSER_ERROR"
+     ELEMENT_NOT_FOUND_ERROR = "ELEMENT_NOT_FOUND_ERROR"
+     OVERLAY_BLOCKED_ERROR = "OVERLAY_BLOCKED_ERROR"
+     VERIFICATION_ERROR = "VERIFICATION_ERROR"
+     PIPELINE = "pipeline"
+     RUN_FLOW = "run-flow"
+         labels = {ActionType.STATUS: "Check Status", ActionType.SCAN: "Scan Targets", ActionType.PURGE: "Purge Cleanable Files", ActionType.RESTART: "Restart Service", ActionType.REPORT: "Generate Report", ActionType.HISTORY: "View Task History", ActionType.TEST: "Run Test Suite", ActionType.CLEAN_TEMP: "Clean Temp Caches", ActionType.RESET_NET: "Reset Network Routing", ActionType.GIT_SYNC: "Sync Git Repositories", ActionType.PIPELINE: "Execute Pipeline", ActionType.RUN_FLOW: "Run XPath Flow"}
+     BROWSER_AUTOMATION = "browser-automation"
+         overrides = {TaskCategoryType.OS_OPTIMIZATION: "OS Optimization", TaskCategoryType.VMWARE_MANAGEMENT: "VMware Management", TaskCategoryType.APP_CACHE: "Application Cache", TaskCategoryType.TEMP_FILES: "Temporary Files"}
+         fallback = self.value.replace("-", " ").title()
+         return overrides.get(self, fallback)
+ class FlowStepActionType(BaseParsableEnum):
+     """Declarative XPath/CDP flow step actions."""
+     NAVIGATE_URL = "navigate_url"
+     WAIT_READY = "wait_ready"
+     WAIT_ABSENT = "wait_absent"
+     CLICK = "click"
+     POINTER_CLICK = "pointer_click"
+     TYPE_TEXT = "type_text"
+     CLEAR_INPUT = "clear_input"
+     PRESS_KEY = "press_key"
+     SCROLL = "scroll"
+     TOGGLE_ALL_SWITCHES = "toggle_all_switches"
+     EXTRACT_TEXT = "extract_text"
+     EXTRACT_LIST = "extract_list"
+     VERIFY_CONDITION = "verify_condition"
+     POLL_UNTIL = "poll_until"
+     SLEEP = "sleep"
+ FlowActionType = FlowStepActionType
+ class VerificationModeType(BaseParsableEnum):
+     """Post-action DOM/URL verification modes."""
+     ANY_PRESENT = "any_present"
+     ALL_PRESENT = "all_present"
+     NONE_PRESENT = "none_present"
+     ATTR_EQUALS = "attr_equals"
+     TEXT_CONTAINS = "text_contains"
+     URL_MATCHES = "url_matches"
+     JS_EXPR = "js_expr"
+ class SelectorStrategyType(BaseParsableEnum):
+     """Selector precedence strategies."""
+     XPATH_FIRST = "xpath_first"
+     CSS_FALLBACK = "css_fallback"
+     BUTTON_CONFIG = "button_config"
+     COORDS_RATIO = "coords_ratio"
+ class OverlayStrategyType(BaseParsableEnum):
+     """Overlay occlusion avoidance modes."""
+     ELEMENT_FROM_POINT = "element_from_point"
+     SAFE_INTERIOR_PROBE = "safe_interior_probe"
+     SCROLL_OFFSET_RETRY = "scroll_offset_retry"
```
