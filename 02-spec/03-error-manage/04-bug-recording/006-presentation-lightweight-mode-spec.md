# Presentation, HTML & Lightweight Smart Fix Mode Specification

**Version:** 1.0.0
**Updated:** 2026-11-29
**Status:** Active (Blind-AI Ready)
**Scope:** Lightweight Presentation/HTML Capture (`file:line`, `methodName`, `xpath`), Compact Smart Prompt Output, and Standalone `report.html`

---

## 1. Executive Summary & When to Use Presentation Mode

Full SQLite Split-DB persistence, stop-time backend log hydration, and multi-file ZIP bundles (`001`–`005`) are designed for deep full-stack defects. However, during UI reviews, HTML slide decks, static prototypes, CSS layout fixes, and lightweight single-component adjustments, engineers and AI agents often need an **instant, zero-backend fix prompt** or a **single-file standalone `report.html`**.

Presentation / Lightweight Mode omits SQLite and ZIP packaging and captures strictly the three deterministic anchors required for an immediate one-shot fix:

1. **Source File Location (`file:line` TS/HTML link)** via a strict 4-tier non-fabrication ladder (`isInferred: true` whenever `line === 0`).
2. **Function / Method Name (`methodName`)** via a 6-tier deterministic resolver.
3. **Deterministic XPath (`xpath`)** via a 7-tier priority ladder that rejects volatile framework IDs and generic SPA root containers.
4. **Prompt-Level Presentation Smart Output**: A compact Markdown smart prompt (`buildPresentationSmartPrompt`) plus an optional standalone single-file `report.html` (`export --html`).

---

## 2. Source File Location (`file:line` TS/HTML Link) — 4-Tier Non-Fabrication Ladder

Fabricating synthetic line numbers (such as defaulting unresolved matches to `line: 1`) is **strictly banned** because it misleads autonomous agents. Every resolved source descriptor MUST conform to `ResolvedSourceInfo`:

```typescript
export interface ResolvedSourceInfo {
  readonly file: string;
  readonly line: number;
  readonly fnName: string;
  readonly isInferred: boolean;
}
```

### 2.1 The 4-Tier Resolution Ladder

| Tier | Mechanism | Condition & Normalization | Line Number & `isInferred` Contract |
| :---: | :--- | :--- | :--- |
| **Tier 1** | **Runtime Stack Parser** (`extractSourceLocationFromStack` / `parseStackLineLocation`) | Parse `(new Error().stack)` frames, filter `IGNORED_STACK_PATTERNS` (`node_modules`, `react-dom`, `zustand`, `chunk-`, `assets/`, recorder internals), strip origin/query tokens via `normalizeStackSourcePath`, ignore generic entrypoint `src/App.tsx`. | Authentic parsed `line > 0` -> `isInferred: false` (or `line: 0, isInferred: true` if unparseable). |
| **Tier 2** | **React Fiber `_debugSource` & Component Map** (`walkFiberForSource` / `readFiberEntry`) | Walk `__reactFiber$` / `__reactInternalInstance$` upward from `el` to `document.body`. Check `_debugSource.fileName` + `lineNumber`, or HTML `data-source-file` / `data-source-line` / `data-tsd-source`. Otherwise match `type.displayName \|\| type.name` in `COMPONENT_FILE_MAP`. | `_debugSource` / `data-source-line` -> `line > 0, isInferred: false`; `COMPONENT_FILE_MAP` -> `line: 0, isInferred: true`. |
| **Tier 3** | **DOM Container Selector Map** (`resolveDomContainerSource`) | Match `el.closest(item.selector)` against ordered `DOM_SELECTOR_MAP` entries or structural heuristics (e.g. `table` row actions vs container). | `line: 0, isInferred: true` (strictly non-fabricated). |
| **Tier 4** | **Route Fallback** (`resolveRouteSource`) | Normalize `currentRoute` (strip `?query` and `#hash`) and match `ROUTE_FILE_MAP`; if unmatched, return `{ file: '', line: 0, fnName: '', isInferred: true }`. | `line: 0, isInferred: true`. |

### 2.2 Static HTML & Slide Presentation Source Attributes

For pure HTML / presentation pages lacking React Fiber internals, DOM nodes MAY annotate authentic source locations using declarative attributes evaluated at Tier 2 before falling back to Tier 3:

- `data-source-file="slides/04-pricing.html"` (repo-relative path only; absolute filesystem paths banned)
- `data-source-line="128"` (1-based line number; if absent or `<= 0`, MUST set `line: 0` and `isInferred: true`)
- `data-audit-component="PricingDeckSlide"` (optional semantic component label)

---

## 3. Function / Method Name (`methodName`) — 6-Tier Resolver

`resolveMethodName(el, trigger, stackInfo, fallbackMethodName)` guarantees an informative, deterministic `methodName` across React handlers and plain HTML elements:

| Tier | Source Checked | Normalization / Output Format |
| :---: | :--- | :--- |
| **1** | Explicit `data-audit-method` attribute | `el.getAttribute('data-audit-method') \|\| el.closest('[data-audit-method]')?.getAttribute('data-audit-method')` (e.g., `handleSaveRule`). |
| **2** | Caller `fallbackMethodName` argument | Explicit method identifier passed directly by wrapper or event dispatcher. |
| **3** | Stack Frame `fnName` (`stackInfo.fnName`) | Authentic function name from Tier 1/2 source resolver, rejecting `'anonymous'` and `'extractSourceLocationFromStack'`. |
| **4** | Explicit `data-action` attribute | `${trigger}:${explicitAction}` (e.g., `click:apply-theme`). |
| **5** | Clean Element Label (`resolveCleanElementLabel`) | Slugified lowercase label when non-empty and not `'Element'`: `${trigger}:${kebabLabel}` (e.g., `click:export-html`). |
| **6** | Tag Name Fallback | `${trigger}:${tagName.toLowerCase()}` (e.g., `click:button`). |

---

## 4. Deterministic XPath (`xpath`) — 7-Tier Priority Ladder

`computeDeterministicXPath(element)` produces resilient, human-readable XPath expressions that survive framework re-renders by rejecting dynamic IDs and generic SPA root wrappers.

### 4.1 Dynamic ID & Generic Container Rejection

```typescript
export const DYNAMIC_ID_PATTERN = /^(radix-|_radix|:r|headlessui-)/i;

export const GENERIC_CONTAINER_IDS = new Set([
  'root',
  'app',
  '__next',
  'main-content',
  'app-root',
]);

export function isDynamicId(id: string | null | undefined): boolean {
  if (!id) return true;
  return DYNAMIC_ID_PATTERN.test(id.trim());
}

export function hasStaticDomId(el: HTMLElement | null): boolean {
  if (!el?.id) return false;
  const cleanId = el.id.trim();
  if (GENERIC_CONTAINER_IDS.has(cleanId)) return false;
  return !isDynamicId(cleanId);
}
```

### 4.2 The 7-Tier XPath Priority Ladder

| Tier | Selector Strategy | XPath Output Format |
| :---: | :--- | :--- |
| **1** | `data-automation-id` on element or ancestor | `//*[@data-automation-id="account-refresh-btn"]` |
| **2** | Instance Container (`data-instance-id` / `id^="instance-card-"`) + child action or text | `//*[@data-instance-id="inst-01"]//*[@data-action="focus"]` or `//*[@data-instance-id="inst-01"]//button[contains(., "Focus")]` |
| **3** | Static DOM `id` (passing `hasStaticDomId`, checking element then interactive ancestors `button[id], a[id], input[id], select[id], textarea[id], [role="button"][id]`) | `//*[@id="btn-apply-split-db"]` |
| **4** | `data-action` on element or ancestor | `//*[@data-action="export-html"]` |
| **5** | `data-tour` / `data-testid` (and `data-ui-name` / `data-ui-id` sub-tier) | `//*[@data-testid="submit-bug-btn"]` |
| **6** | Semantic Interactive Text (`button`, `a`, `span`, `label`, `[role="button"]`, `[role="tab"]`, single-line text `2..30` chars) | `//button[contains(., "Save Changes")]` |
| **7** | Structural Ancestor Fallback (walks upward until non-generic static-ID ancestor or `document.body`) | `//*[@id="settings-panel"]/div[2]/button[1]` or `//main[1]/section[1]/button[2]` |

---

## 5. Prompt-Level Presentation Smart Output & Standalone `report.html`

### 5.1 Compact Markdown Smart Prompt Template

Presentation Mode generates a concise, high-signal Markdown block suitable for instant paste into an IDE chat or CLI agent without database files or image dumps:

```markdown

# Presentation Fix: <issueTitle>

- **Route:** `<route>`
- **Source:** [<file>:<line>](<file>#L<line>) <!-- or `<file>` (line: unknown, isInferred: true) when line === 0 -->
- **Method:** `<methodName>`
- **XPath:** `<xpath>`
- **Hierarchy:** `<componentHierarchy joined by ' > '>`
- **Note / Error:** `<sanitizedNoteOrError>`

Fix the target behavior at `<file>` (`<methodName>`) matching XPath `<xpath>` while preserving layout parity and positive boolean conventions.
```

Strict invariants for Smart Prompt synthesis:

1. **Zero Base64 Leakage**: Never inline `data:image/` URIs inside the Markdown smart prompt.
2. **Strictly Repo-Relative Paths**: `file` MUST be repository-relative (`src/...`, `slides/...`), never an OS drive path or `file:` URI.
3. **Honest Line Citation**: Emit `[file:line](file#Lline)` only when `line > 0 && !isInferred`. When `line === 0`, emit `` `file` (line: inferred) `` and never fabricate `#L1`.

### 5.2 Standalone Single-File `report.html` Contract (`export --html`)

When invoked via UI ("Export Presentation HTML") or CLI (`agm bug export <id> --html` / `gitmap bug export <id> --html`), the system emits a standalone `report.html`:

1. **Single-File Self-Containment**: Zero external `<script src>`, zero external `<link rel="stylesheet">`, zero third-party fonts/CDNs. Opens cleanly via local browser or offline attachment.
2. **Unified Dark-Glass Tokens**: Reuses `--ui-surface-1` (`#121214`), `--ui-surface-2` (`#1c1c20`), `--ui-border-subtle`, `--ui-text-primary` (`#f4f4f5`), and `--ui-text-secondary` (`#a1a1aa`) defined in [`04-notification-colors.md`](../02-error-architecture/04-notification-colors.md).
3. **Embedded Redacted JSON Payload**: Embeds sanitized `PresentationReportPayload` inside `<script type="application/json" id="presentation-bug-data">...</script>` after running the PII/secret redactor (`001` §6) and escaping `</` sequences (`<\/`) to prevent script breakout.
4. **Interactive Smart-Fix Copy**: Includes a self-contained inline vanilla JS handler with clipboard API + fallback `<textarea>` copy for the Markdown Smart Prompt (`buildPresentationSmartPrompt`).
5. **HUD Self-Exclusion**: Root viewer controls carry `data-recorder-hud="true"` and `data-audit-ignore="true"` so inspecting `report.html` never triggers recursive capture.

### 5.3 Complete Copyable Standalone `report.html` Generator (`export --html`)

```typescript
function escapeJsonForHtmlScript(payload: unknown): string {
  return JSON.stringify(payload, null, 2).replace(/</g, '\\u003c').replace(/<\/script/gi, '<\\/script');
}

function escapeHtmlText(raw: string): string {
  return raw.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

export function buildPresentationHtmlReport(
  title: string,
  redactedPayload: Record<string, unknown>,
  smartPromptMarkdown: string
): string {
  const safeJson = escapeJsonForHtmlScript(redactedPayload);
  const safeTitle = escapeHtmlText(title);
  const safePrompt = escapeHtmlText(smartPromptMarkdown);
  return `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>Presentation Bug Report — ${safeTitle}</title>
<style>
:root{--bg:#0c0d12;--panel:#101218;--card:#121214;--border:#1e2430;--fg:#f4f4f5;--muted:#a1a1aa;--accent:#22d3ee}
*{box-sizing:border-box}body{margin:0;padding:24px;background:var(--bg);color:var(--fg);font:14px/1.5 system-ui,-apple-system,sans-serif}
.wrap{max-width:960px;margin:0 auto;display:grid;gap:16px}.card{background:var(--panel);border:1px solid var(--border);border-radius:6px;padding:16px}
.btn{background:#164e63;color:#ecfeff;border:1px solid #0891b2;border-radius:4px;padding:6px 12px;cursor:pointer;font-weight:600}
pre{background:#08090d;border:1px solid var(--border);border-radius:4px;padding:12px;overflow:auto;font:12px/1.5 ui-monospace,monospace;white-space:pre-wrap}
</style>
</head>
<body>
<div class="wrap" data-recorder-hud="true" data-audit-ignore="true">
  <div class="card" style="display:flex;justify-content:space-between;align-items:center;gap:12px">
    <div><h1 style="margin:0;font-size:18px">${safeTitle}</h1><p style="margin:4px 0 0;color:var(--muted);font-size:12px">Standalone Redacted Presentation Bug Report (Offline Safe)</p></div>
    <button id="copy-smart-btn" class="btn" type="button">Copy Smart Fix Prompt</button>
  </div>
  <div class="card"><h2 style="margin:0 0 8px;font-size:14px">Presentation Smart Prompt</h2><pre id="smart-prompt-pre">${safePrompt}</pre></div>
</div>
<script type="application/json" id="presentation-bug-data">${safeJson}</script>
<script>
document.getElementById('copy-smart-btn')?.addEventListener('click', async function () {
  var text = document.getElementById('smart-prompt-pre')?.textContent || '';
  try { if (navigator.clipboard) { await navigator.clipboard.writeText(text); this.textContent = 'Copied'; return; } } catch (_) {}
  var ta = document.createElement('textarea'); ta.value = text; document.body.appendChild(ta); ta.select();
  document.execCommand('copy'); document.body.removeChild(ta); this.textContent = 'Copied';
});
</script>
</body>
</html>\n`;
}
```

---

## 6. Copyable TypeScript Reference Helper

All helper functions below enforce `<= 15` lines per function, zero nested `if` statements, positive `is*`/`has*` booleans, and deterministic non-fabricated line reporting:

```typescript
export interface PresentationSourceLocation {
  readonly file: string;
  readonly line: number;
  readonly fnName: string;
  readonly isInferred: boolean;
}

export interface PresentationFixTarget {
  readonly route: string;
  readonly file: string;
  readonly line: number;
  readonly isInferred: boolean;
  readonly methodName: string;
  readonly xpath: string;
  readonly componentHierarchy: string[];
  readonly tagName: string;
  readonly cleanLabel: string;
}

export interface PresentationSmartPromptOptions {
  readonly title: string;
  readonly target: PresentationFixTarget;
  readonly noteOrError?: string;
  readonly expectedBehavior?: string;
}

export interface PresentationCaptureDeps {
  readonly resolveSource: (el: Element | null, route: string) => PresentationSourceLocation;
  readonly resolveMethodName: (el: HTMLElement | null, trigger: string, fnName: string, fallbackMethod?: string) => string;
  readonly resolveXPath: (el: Element | null) => string;
  readonly resolveHierarchy: (el: Element | null, route: string) => string[];
  readonly resolveCleanLabel: (el: HTMLElement | null) => string;
}

function resolveCurrentRoute(): string {
  if (typeof window === 'undefined') return '/';
  return `${window.location.pathname || '/'}${window.location.search || ''}${window.location.hash || ''}`;
}

export function extractPresentationFixTarget(
  element: Element | null,
  deps: PresentationCaptureDeps,
  trigger = 'click',
  fallbackMethod?: string
): PresentationFixTarget {
  const route = resolveCurrentRoute();
  const source = deps.resolveSource(element, route);
  const htmlEl = element instanceof HTMLElement ? element : null;
  const line = source.line > 0 ? source.line : 0;
  const isInferred = Boolean(source.isInferred || line === 0);

  return {
    route,
    file: source.file,
    line,
    isInferred,
    methodName: deps.resolveMethodName(htmlEl, trigger, source.fnName, fallbackMethod),
    xpath: deps.resolveXPath(element) || '/html/body',
    componentHierarchy: deps.resolveHierarchy(element, route),
    tagName: (element?.tagName || 'DIV').toUpperCase(),
    cleanLabel: deps.resolveCleanLabel(htmlEl) || 'Element',
  };
}

function formatPresentationSourceLine(target: PresentationFixTarget): string {
  if (!target.file) return '`unresolved` (line: unknown, isInferred: true)';
  if (target.line > 0 && !target.isInferred) {
    return `[${target.file}:${target.line}](${target.file}#L${target.line})`;
  }
  return `\`${target.file}\` (line: unknown, isInferred: true)`;
}

export function buildPresentationSmartPrompt(opts: PresentationSmartPromptOptions): string {
  const { title, target, noteOrError, expectedBehavior } = opts;
  const sourceRef = formatPresentationSourceLine(target);
  const hierarchy = target.componentHierarchy.join(' > ') || target.route;
  const lines = [
    `# Presentation Fix: ${title.trim() || target.cleanLabel}`,
    '',
    `- **Route:** \`${target.route}\``,
    `- **Source:** ${sourceRef}`,
    `- **Method:** \`${target.methodName}\``,
    `- **XPath:** \`${target.xpath}\``,
    `- **Hierarchy:** \`${hierarchy}\``,
  ];
  if (noteOrError?.trim()) lines.push(`- **Note / Error:** ${noteOrError.trim()}`);
  if (expectedBehavior?.trim()) lines.push(`- **Expected:** ${expectedBehavior.trim()}`);
  lines.push('', `Fix \`${target.methodName}\` targeting \`${target.xpath}\` in \`${target.file || target.route}\`.`);
  return lines.join('\n');
}
```

---

## 7. Presentation Mode Verification Checklist

- [ ] `extractPresentationFixTarget` uses the 4-tier non-fabrication source ladder and sets `isInferred: true` whenever `line === 0`.
- [ ] `resolveMethodName` evaluates all 6 tiers (`data-audit-method` -> fallback -> stack `fnName` -> `data-action` -> clean label -> tag).
- [ ] `computeDeterministicXPath` enforces all 7 tiers and rejects `radix-`, `_radix`, `:r`, `headlessui-`, and generic IDs (`root`, `app`, `__next`, `main-content`, `app-root`).
- [ ] `buildPresentationSmartPrompt` emits strictly repo-relative paths, zero base64 data URIs, and never fabricates `#L1`.
- [ ] `report.html` generated by `export --html` is standalone single-file HTML5 with zero external assets, escaped embedded JSON, and PII redaction applied.

---

## 8. Cross-References

| Document | Purpose |
| :--- | :--- |
| [001-bug-record-schema-spec.md](./001-bug-record-schema-spec.md) | PII/secret redaction contract and registered code `18258` (`BUG-PROMPT-SYNTHESIS-FAILED`) |
| [002-recording-pipeline-spec.md](./002-recording-pipeline-spec.md) | Stage 3 surfacing integration and CLI parity table |
| [004-ui-hud-and-explorer-spec.md](./004-ui-hud-and-explorer-spec.md) | Frontend HUD, `DomEventInterceptor`, and Event Explorer Tier 3 copy integration |
| [005-cli-and-cross-stack-adapters-spec.md](./005-cli-and-cross-stack-adapters-spec.md) | `agm bug export --html` / `agm bug md --prompt smart` and PHP/HTML adapter |
| [007-blind-ai-400-step-bug-recording-roadmap.md](./007-blind-ai-400-step-bug-recording-roadmap.md) | Phase 4 (`Step 126`–`Step 195`) and Phase 8 (`Step 336`–`Step 375`) implementation roadmap |
| [008-bug-recording-checklists-and-gates.md](./008-bug-recording-checklists-and-gates.md) | Acceptance criteria `AC-BUG-010` and automated verification gates |
| [Notification Colors & Design Tokens](../02-error-architecture/04-notification-colors.md) | Shared `--ui-*` dark-glass tokens reused by `report.html` |
