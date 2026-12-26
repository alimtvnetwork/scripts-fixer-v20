# UI HUD, DOM Interceptor, Screenshot & Event Explorer Specification

**Version:** 3.3.0
**Updated:** 2026-11-29
**Status:** Active (Blind-AI Ready)
**Scope:** TypeScript Frontend Architecture (`RecorderFloatingHud`, `DomEventInterceptor`, `interceptedSafeInvoke`, `EventExplorer`, `BugReplayOverlay`)

---

## 1. Executive Summary

This specification provides complete, implementation-ready TypeScript contracts and algorithms for the frontend layer of the unified Bug Recorder:

1. Floating Draggable HUD (with viewport resize clamping, bounded note bar, auto-flipping export dropdown, monotonic timer, counters, and minimize/pause controls).
2. DOM Event Interceptor (clicks, inputs, SPA navigation, console/unhandled errors, `MutationObserver`, optional throttled hover, and `interceptedSafeInvoke` caller attribution).
3. Dual-Mode Screenshot Capture (synchronous locator ring + 10-step `<foreignObject>` SVG rasterization + bounded RAM preview cache).
4. Event Explorer (4-tier hierarchy, `w-1.5` fixed splitter, Before/After preview, lightbox focus restoration).
5. Previous Bugs Modal & Replay Spotlight Overlay (`0.5x`, `1x`, `2x`, `4x` playback speeds).

All UI nodes rendered by the recorder MUST include `data-recorder-hud="true"` and `data-audit-ignore="true"` so the interceptor never records its own controls.

---

## 2. Floating Draggable HUD

### 2.1 Structural & Visual Contract

- **Corner Radius**: `rounded-[6px]` (5–6px). `rounded-full` is forbidden on HUD containers.
- **Overflow**: `overflow-visible` on the root HUD container so child popovers (`z-[10100]`) never clip.
- **Timer**: Displays `MM:SS` formatted elapsed active recording time; paused intervals MUST be excluded from `elapsedMs`.
- **Counters**: Live `stepCount` and `errorCount` badges updated atomically on each persisted event.
- **Controls**:
  - Drag handle (`cursor-grab active:cursor-grabbing`)
  - Pause / Resume toggle (`isPaused`)
  - Note toggle (`isNoteBarOpen`) — opens inline bounded note input (`eventType: 'note'`)
  - Minimize / Expand toggle (`isMinimized`) — collapses to `h-7` (`28px`) pill-free bar: `[06-bug] MM:SS [Expand ^]`
  - Stop & Export dropdown (`isExportMenuOpen`) — auto-flips upward/leftward near viewport edges, exposing ZIP bundle, V6/V7 prompt, Presentation Smart Fix, and standalone `report.html`

### 2.2 Viewport Resize Clamping & Note Bar Bounds (TypeScript)

```typescript
export interface HudPosition {
  x: number;
  y: number;
}

export interface HudBoundsConfig {
  marginPx: number; // Mandatory 8px
  viewportWidth: number;
  viewportHeight: number;
  hudWidth: number;
  hudHeight: number;
}

/** Clamps HUD coordinates inside [8, viewport - size - 8]. */
export function clampHudPosition(pos: HudPosition, cfg: HudBoundsConfig): HudPosition {
  const minX = cfg.marginPx;
  const minY = cfg.marginPx;
  const maxX = Math.max(minX, cfg.viewportWidth - cfg.hudWidth - cfg.marginPx);
  const maxY = Math.max(minY, cfg.viewportHeight - cfg.hudHeight - cfg.marginPx);
  return {
    x: Math.min(Math.max(pos.x, minX), maxX),
    y: Math.min(Math.max(pos.y, minY), maxY),
  };
}

/** Computes safe note bar max-width and alignment so it never overflows the viewport. */
export function computeNoteBarBounds(
  hudRect: DOMRect,
  viewportWidth: number,
  viewportHeight: number,
  marginPx = 8
): { hasUpwardPlacement: boolean; hasRightAlignment: boolean; maxWidthPx: number } {
  const spaceBelow = viewportHeight - hudRect.bottom - marginPx;
  const spaceAbove = hudRect.top - marginPx;
  const hasUpwardPlacement = spaceBelow < 96 && spaceAbove > spaceBelow;
  const hasRightAlignment = hudRect.left + 320 > viewportWidth - marginPx;
  const maxWidthPx = Math.max(200, Math.min(360, viewportWidth - marginPx * 2));
  return { hasUpwardPlacement, hasRightAlignment, maxWidthPx };
}
```

### 2.3 Auto-Flipping Export Dropdown & Monotonic Timer (TypeScript)

```typescript
export interface DropdownPlacement {
  vertical: 'bottom' | 'top';
  horizontal: 'left' | 'right';
}

export function computeExportDropdownPlacement(
  triggerRect: DOMRect,
  menuWidth: number,
  menuHeight: number,
  marginPx = 8
): DropdownPlacement {
  const hasRoomBelow = triggerRect.bottom + menuHeight + marginPx <= window.innerHeight;
  const hasRoomRight = triggerRect.left + menuWidth + marginPx <= window.innerWidth;
  return {
    vertical: hasRoomBelow ? 'bottom' : 'top',
    horizontal: hasRoomRight ? 'left' : 'right',
  };
}

export class MonotonicRecordingTimer {
  private startedAtMs = 0;
  private accumulatedMs = 0;
  private pausedAtMs: number | null = null;

  start(): void {
    this.startedAtMs = performance.now();
    this.accumulatedMs = 0;
    this.pausedAtMs = null;
  }

  pause(): void {
    if (this.pausedAtMs !== null) return;
    this.pausedAtMs = performance.now();
    this.accumulatedMs += this.pausedAtMs - this.startedAtMs;
  }

  resume(): void {
    if (this.pausedAtMs === null) return;
    this.startedAtMs = performance.now();
    this.pausedAtMs = null;
  }

  getElapsedMs(): number {
    if (this.pausedAtMs !== null) return Math.round(this.accumulatedMs);
    return Math.round(this.accumulatedMs + (performance.now() - this.startedAtMs));
  }

  formatMMSS(): string {
    const totalSec = Math.floor(this.getElapsedMs() / 1000);
    const mm = String(Math.floor(totalSec / 60)).padStart(2, '0');
    const ss = String(totalSec % 60).padStart(2, '0');
    return `${mm}:${ss}`;
  }
}
```

### 2.4 Resize Listener Binding

```typescript
export function bindHudResizeClamp(
  hudElement: HTMLElement,
  getPos: () => HudPosition,
  setPos: (next: HudPosition) => void
): () => void {
  const onResize = () => {
    const rect = hudElement.getBoundingClientRect();
    setPos(
      clampHudPosition(getPos(), {
        marginPx: 8,
        viewportWidth: window.innerWidth,
        viewportHeight: window.innerHeight,
        hudWidth: rect.width,
        hudHeight: rect.height,
      })
    );
  };
  window.addEventListener('resize', onResize, { passive: true });
  return () => window.removeEventListener('resize', onResize);
}
```

---

## 3. DOM Event Interceptor & Backend Attribution

### 3.1 Event Filtering & Self-Recording Shield

Every listener MUST evaluate `isRecorderOwnedNode(target)` first:

```typescript
export function isRecorderOwnedNode(target: EventTarget | null): boolean {
  if (!(target instanceof Element)) return false;
  return Boolean(
    target.closest('[data-recorder-hud="true"], [data-recorder-modal="true"], [data-audit-ignore="true"]')
  );
}
```

### 3.2 Selector, Deterministic XPath & Sanitized Text

For full multi-tier XPath prioritization rejecting dynamic IDs (`radix-`, `:r`, `headlessui-`) and generic SPA root containers (`root`, `app`, `__next`), integrate [`006-presentation-lightweight-mode-spec.md`](./006-presentation-lightweight-mode-spec.md) §4 alongside structural fallback:

```typescript
export function computeCanonicalXPath(el: Element): string {
  if (el === document.body) return '/html/body';
  const parts: string[] = [];
  let current: Element | null = el;
  while (current && current.nodeType === Node.ELEMENT_NODE) {
    let index = 1;
    let sibling = current.previousElementSibling;
    while (sibling) {
      if (sibling.tagName === current.tagName) index++;
      sibling = sibling.previousElementSibling;
    }
    const tag = current.tagName.toLowerCase();
    parts.unshift(`${tag}[${index}]`);
    current = current.parentElement;
  }
  return '/' + parts.join('/');
}

export function isSensitiveElement(el: Element): boolean {
  if (el.closest('[data-sensitive="true"]')) return true;
  if (el instanceof HTMLInputElement) {
    const ac = el.getAttribute('autocomplete') ?? '';
    return el.type === 'password' || ac.includes('password');
  }
  return false;
}
```

### 3.3 Interceptor Listeners (Clicks, Inputs, Navigation, Errors, MutationObserver, Optional Hover)

```typescript
export interface InterceptorOptions {
  hasHoverCapture: boolean;   // Default: false; optional throttled 250ms hover
  hoverDebounceMs: number;    // 250ms
  inputDebounceMs: number;    // 300ms
  roiClickSuppressMs: number; // 350ms
  onStepCaptured: (draft: CapturedStepDraft) => Promise<void>;
}

export interface CapturedStepDraft {
  eventType: 'click' | 'input' | 'navigation' | 'error' | 'api' | 'roi' | 'hover' | 'note';
  targetSelector: string;
  targetXpath: string;
  targetTag: string;
  targetText: string;
  route: string;
  coordinatesJson: string;
  deltaData?: string;
  domContext: string;
  errorMessage?: string;
  backendTrace?: string;
  hasDomMutation: boolean;
}

export class DomEventInterceptor {
  private lastRoiDragEndMs = 0;
  private hoverTimers = new Map<string, number>();
  private inputTimers = new WeakMap<Element, number>();
  private mutationObserver: MutationObserver | null = null;
  private hasRecentMutation = false;
  private cleanups: Array<() => void> = [];

  constructor(private readonly opts: InterceptorOptions) {}

  markRoiDragEnded(): void {
    this.lastRoiDragEndMs = performance.now();
  }

  mount(): void {
    this.mountClickListener();
    this.mountInputListener();
    this.mountNavigationObserver();
    this.mountErrorListeners();
    this.mountMutationObserver();
    if (this.opts.hasHoverCapture) this.mountHoverListener();
  }

  unmount(): void {
    for (const fn of this.cleanups) fn();
    this.cleanups = [];
    this.mutationObserver?.disconnect();
    this.hoverTimers.forEach((id) => window.clearTimeout(id));
    this.hoverTimers.clear();
  }

  private mountClickListener(): void {
    const handler = (e: MouseEvent) => {
      if (isRecorderOwnedNode(e.target)) return;
      if (performance.now() - this.lastRoiDragEndMs < this.opts.roiClickSuppressMs) return;
      const el = e.target instanceof Element ? e.target : document.body;
      void this.opts.onStepCaptured(this.buildDraft('click', el, e.clientX, e.clientY));
    };
    window.addEventListener('click', handler, true);
    this.cleanups.push(() => window.removeEventListener('click', handler, true));
  }

  private mountInputListener(): void {
    const handler = (e: Event) => {
      if (!(e.target instanceof Element) || isRecorderOwnedNode(e.target)) return;
      const el = e.target;
      const prev = this.inputTimers.get(el);
      if (prev) window.clearTimeout(prev);
      const timer = window.setTimeout(() => {
        const value = isSensitiveElement(el)
          ? '[REDACTED_INPUT]'
          : (el as HTMLInputElement).value ?? '';
        const draft = this.buildDraft('input', el, 0, 0);
        draft.deltaData = JSON.stringify({ value });
        void this.opts.onStepCaptured(draft);
      }, this.opts.inputDebounceMs);
      this.inputTimers.set(el, timer);
    };
    window.addEventListener('input', handler, true);
    this.cleanups.push(() => window.removeEventListener('input', handler, true));
  }

  private mountNavigationObserver(): void {
    let lastRoute = window.location.pathname + window.location.search;
    let navTimer: number | null = null;
    const emitNav = () => {
      const nextRoute = window.location.pathname + window.location.search;
      if (nextRoute === lastRoute) return;
      const fromRoute = lastRoute;
      lastRoute = nextRoute;
      if (navTimer) window.clearTimeout(navTimer);
      navTimer = window.setTimeout(() => {
        const draft = this.buildDraft('navigation', document.body, 0, 0);
        draft.deltaData = JSON.stringify({ fromRoute, toRoute: nextRoute });
        void this.opts.onStepCaptured(draft);
      }, 150);
    };
    const origPush = history.pushState.bind(history);
    const origReplace = history.replaceState.bind(history);
    history.pushState = (...args) => { origPush(...args); emitNav(); };
    history.replaceState = (...args) => { origReplace(...args); emitNav(); };
    window.addEventListener('popstate', emitNav);
    this.cleanups.push(() => {
      history.pushState = origPush;
      history.replaceState = origReplace;
      window.removeEventListener('popstate', emitNav);
    });
  }

  private mountErrorListeners(): void {
    const onErr = (e: ErrorEvent) => {
      const draft = this.buildDraft('error', document.body, 0, 0);
      draft.errorMessage = e.message;
      draft.backendTrace = JSON.stringify({ filename: e.filename, lineno: e.lineno, colno: e.colno });
      void this.opts.onStepCaptured(draft);
    };
    const onRej = (e: PromiseRejectionEvent) => {
      const draft = this.buildDraft('error', document.body, 0, 0);
      draft.errorMessage = e.reason instanceof Error ? e.reason.message : String(e.reason);
      void this.opts.onStepCaptured(draft);
    };
    window.addEventListener('error', onErr);
    window.addEventListener('unhandledrejection', onRej);
    this.cleanups.push(() => {
      window.removeEventListener('error', onErr);
      window.removeEventListener('unhandledrejection', onRej);
    });
  }

  private mountMutationObserver(): void {
    this.mutationObserver = new MutationObserver((records) => {
      const isExternal = records.some((r) => !isRecorderOwnedNode(r.target));
      if (isExternal) this.hasRecentMutation = true;
    });
    this.mutationObserver.observe(document.body, { childList: true, subtree: true, attributes: true });
  }

  private mountHoverListener(): void {
    const handler = (e: MouseEvent) => {
      if (!(e.target instanceof Element) || isRecorderOwnedNode(e.target)) return;
      const interactive = e.target.closest('button, a, input, select, [role="button"]');
      if (!interactive) return;
      const xpath = computeCanonicalXPath(interactive);
      const key = `${window.location.pathname}:${xpath}`;
      const existing = this.hoverTimers.get(key);
      if (existing) window.clearTimeout(existing);
      const timer = window.setTimeout(() => {
        this.hoverTimers.delete(key);
        void this.opts.onStepCaptured(this.buildDraft('hover', interactive, e.clientX, e.clientY));
      }, this.opts.hoverDebounceMs);
      this.hoverTimers.set(key, timer);
    };
    window.addEventListener('mouseover', handler, { passive: true, capture: true });
    this.cleanups.push(() => window.removeEventListener('mouseover', handler, true));
  }

  private buildDraft(
    eventType: CapturedStepDraft['eventType'],
    el: Element,
    clientX: number,
    clientY: number
  ): CapturedStepDraft {
    const rect = el.getBoundingClientRect();
    const hasMut = this.hasRecentMutation;
    this.hasRecentMutation = false;
    return {
      eventType,
      targetSelector: el.id ? `#${el.id}` : el.tagName.toLowerCase(),
      targetXpath: computeCanonicalXPath(el),
      targetTag: el.tagName,
      targetText: isSensitiveElement(el) ? '[REDACTED_INPUT]' : (el.textContent ?? '').trim().slice(0, 120),
      route: window.location.pathname + window.location.search,
      coordinatesJson: JSON.stringify({
        clientX,
        clientY,
        viewportWidth: window.innerWidth,
        viewportHeight: window.innerHeight,
        elementRect: { x: rect.x, y: rect.y, width: rect.width, height: rect.height },
      }),
      domContext: isSensitiveElement(el) ? '<input type="password" value="[REDACTED_INPUT]" />' : el.outerHTML.slice(0, 1024),
      hasDomMutation: hasMut,
    };
  }
}
```

### 3.4 `interceptedSafeInvoke` Caller Attribution & `BACKEND_COMMAND_MAP`

Every frontend IPC or REST command MUST execute through `interceptedSafeInvoke` so Tier 1 Inspector records exact handler attribution (`command`, `handler`, `sourceFile`, `lineNumber`, `durationMs`, `status`, `statusCode`). Failures route directly into the error store (`captureException` / `trackWarning`) and return a typed failure envelope — never silently swallowed:

```typescript
export interface BackendHandlerLocation {
  readonly functionName: string;
  readonly fileName: string;
  readonly lineNumber: number;
}

export interface InvocationCallerContext {
  readonly callerSource?: string;
  readonly handlerFunction?: string;
  readonly sourceFile?: string;
  readonly lineNumber?: number;
}

export interface SafeInvokeResult<T> {
  readonly isSuccess: boolean;
  readonly data?: T;
  readonly errorMessage?: string;
  readonly statusCode: number;
}

export const BACKEND_COMMAND_ATTRIBUTION: Record<string, BackendHandlerLocation> = {
  bug_record_start: {
    functionName: 'bug_record_start',
    fileName: 'src-tauri/src/commands/bug_record.rs',
    lineNumber: 34,
  },
  bug_record_append_step: {
    functionName: 'bug_record_append_step',
    fileName: 'src-tauri/src/commands/bug_record.rs',
    lineNumber: 78,
  },
  bug_record_stop: {
    functionName: 'bug_record_stop',
    fileName: 'src-tauri/src/commands/bug_record.rs',
    lineNumber: 124,
  },
  focus_or_launch_instance: {
    functionName: 'focus_resolved_conversation',
    fileName: 'src-tauri/src/modules/instance/focus_activation.rs',
    lineNumber: 71,
  },
};

export async function interceptedSafeInvoke<T>(
  command: string,
  payload: Record<string, unknown>,
  rawInvoke: (cmd: string, args: Record<string, unknown>) => Promise<T>,
  recordTrace: (entry: Record<string, unknown>) => void,
  onError: (err: unknown, cmd: string, caller?: string) => void,
  context?: InvocationCallerContext
): Promise<SafeInvokeResult<T>> {
  const startedAt = performance.now();
  const mapping = BACKEND_COMMAND_ATTRIBUTION[command];
  const handler = mapping?.functionName ?? context?.handlerFunction ?? 'unknown';
  const sourceFile = mapping?.fileName ?? context?.sourceFile ?? 'unknown';
  const lineNumber = mapping?.lineNumber ?? context?.lineNumber ?? 0;

  try {
    const data = await rawInvoke(command, payload);
    const durationMs = Math.round(performance.now() - startedAt);
    recordTrace({ command, handler, sourceFile, lineNumber, callerSource: context?.callerSource ?? '', durationMs, isSuccess: true, statusCode: 0 });
    return { isSuccess: true, data, statusCode: 0 };
  } catch (err: unknown) {
    const durationMs = Math.round(performance.now() - startedAt);
    const errorMessage = err instanceof Error ? err.message : String(err);
    recordTrace({ command, handler, sourceFile, lineNumber, callerSource: context?.callerSource ?? '', durationMs, isSuccess: false, statusCode: 18250, errorMessage });
    onError(err, command, context?.callerSource);
    return { isSuccess: false, errorMessage, statusCode: 18250 };
  }
}
```

---

## 4. Dual-Mode Screenshot Capture & RAM Preview Cache

### 4.1 Sync Locator Ring + Async 10-Step `<foreignObject>` SVG Rasterization

1. **Synchronous Phase (0ms)**: Immediately record `clientX`, `clientY`, and `elementRect` for the `#ef4444` 32px locator ring and render the 64px `#06b6d4` spring ripple (`recorderSpringPulse`).
2. **Asynchronous Phase**: Execute the 10-step sanitized `<foreignObject>` pipeline defined in [`002-recording-pipeline-spec.md`](./002-recording-pipeline-spec.md) §5 (`document.documentElement.cloneNode(true)`, strip `[data-recorder-hud="true"]` / `<script>` / `<iframe>`, mask `[data-sensitive="true"]` / `input[type="password"]`, prune heavy offscreen subtrees, stabilize heights, inline same-origin styles, substitute canvas bitmaps, mirror form states, sanitize images, rasterize to canvas with timeout guard and 10x10 pixel check). Failures emit `18260` (`BUG-SVG-RASTERIZATION-FAILED`) and degrade to `captureViewportCanvasFallback`.
3. **Bounded RAM Preview Cache**: Store recent thumbnails/full frames in an in-memory LRU cache (`maxEntries = 100`) keyed by `${stepId}:before` and `${stepId}:after` so the Event Explorer renders previews instantaneously without waiting for disk reads.

```typescript
export type ScreenshotKindType = 'fullpage' | 'diagram' | 'viewport' | 'crop';

export class RamScreenshotCache {
  private cache = new Map<string, string>(); // key: `${stepId}:${variant}` -> objectUrl or base64
  constructor(private readonly maxEntries = 100) {}

  set(stepId: string, variant: 'before' | 'after', dataUrl: string): void {
    const key = `${stepId}:${variant}`;
    if (this.cache.has(key)) this.cache.delete(key);
    this.cache.set(key, dataUrl);
    if (this.cache.size > this.maxEntries) {
      const oldestKey = this.cache.keys().next().value;
      if (oldestKey) this.cache.delete(oldestKey);
    }
  }

  get(stepId: string, variant: 'before' | 'after'): string | undefined {
    const key = `${stepId}:${variant}`;
    const val = this.cache.get(key);
    if (!val) return undefined;
    this.cache.delete(key);
    this.cache.set(key, val);
    return val;
  }

  clear(): void {
    this.cache.clear();
  }
}

export async function rasterizeViewportSvg(
  root: HTMLElement = document.documentElement,
  kind: ScreenshotKindType = 'viewport'
): Promise<{ blob: Blob; dataUrl: string; screenshotKind: ScreenshotKindType }> {
  const width = window.innerWidth;
  const height = window.innerHeight;
  const clone = root.cloneNode(true) as HTMLElement;
  clone.querySelectorAll('[data-recorder-hud="true"], [data-recorder-modal="true"], script, noscript, iframe, link[rel="stylesheet"]').forEach((n) => n.remove());
  clone.querySelectorAll('input[type="password"], [data-sensitive="true"]').forEach((n) => {
    if (n instanceof HTMLInputElement) n.value = '••••••••';
    else (n as HTMLElement).style.filter = 'blur(6px)';
  });
  const xml = new XMLSerializer().serializeToString(clone);
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${width}" height="${height}"><foreignObject width="100%" height="100%">${xml}</foreignObject></svg>`;
  const svgBlob = new Blob([svg], { type: 'image/svg+xml;charset=utf-8' });
  const url = URL.createObjectURL(svgBlob);
  try {
    const img = await loadImage(url);
    const canvas = document.createElement('canvas');
    canvas.width = width;
    canvas.height = height;
    const ctx = canvas.getContext('2d');
    if (!ctx) throw new Error('BUG-SVG-RASTERIZATION-FAILED: 2D context unavailable');
    ctx.drawImage(img, 0, 0);
    const dataUrl = canvas.toDataURL('image/webp', 0.85);
    const blob = await new Promise<Blob>((res, rej) =>
      canvas.toBlob((b) => (b ? res(b) : rej(new Error('BUG-SVG-RASTERIZATION-FAILED'))), 'image/webp', 0.85)
    );
    return { blob, dataUrl, screenshotKind: kind };
  } finally {
    URL.revokeObjectURL(url);
  }
}

function loadImage(src: string): Promise<HTMLImageElement> {
  return new Promise((resolve, reject) => {
    const img = new Image();
    img.onload = () => resolve(img);
    img.onerror = () => reject(new Error('BUG-SVG-RASTERIZATION-FAILED: image decode error'));
    img.src = src;
  });
}

### 4.2 Complete Copyable DOM-Capture Helpers (`Steps 3–8 & 10`)

Implement every helper below in modular `<= 15`-line functions (`src/lib/recorder/fullPageCaptureDom.ts`) using positive booleans, early returns, and zero silent errors:

```typescript
// src/lib/recorder/fullPageCaptureDom.ts
export function pruneHeavyOffscreenSubtrees(cloneRoot: HTMLElement): void {
  const skipSelector = '[data-recorder-ui="true"], [data-recorder-modal="true"], script, noscript, template';
  cloneRoot.querySelectorAll(skipSelector).forEach((el) => el.remove());
  cloneRoot.querySelectorAll('video, iframe').forEach((el) => {
    const htmlEl = el as HTMLElement;
    const isHidden = htmlEl.style?.display === 'none' || htmlEl.style?.visibility === 'hidden';
    if (isHidden) htmlEl.remove();
  });
}

export function replaceViewportRelativeHeights(cloneRoot: HTMLElement, vw: number, vh: number): void {
  const nodes = cloneRoot.querySelectorAll<HTMLElement>('*');
  nodes.forEach((node) => {
    const inlineHeight = node.style.height;
    if (inlineHeight.endsWith('vh') || inlineHeight.endsWith('dvh')) {
      const pct = parseFloat(inlineHeight);
      if (Number.isFinite(pct)) node.style.height = `${Math.round((pct / 100) * vh)}px`;
    }
    const inlineWidth = node.style.width;
    if (inlineWidth.endsWith('vw') || inlineWidth.endsWith('dvw')) {
      const pct = parseFloat(inlineWidth);
      if (Number.isFinite(pct)) node.style.width = `${Math.round((pct / 100) * vw)}px`;
    }
  });
}

export function sanitizeCssRulesForSvg(cssText: string): string {
  return cssText
    .replace(/@font-face\s*\{[^}]*\}/gi, '/* external font-face stripped for clean SVG canvas */')
    .replace(/@import\s+[^;]+;/gi, '');
}

export function inlineDocumentStyles(srcRoot: Document, cloneRoot: HTMLElement): void {
  const chunks: string[] = [];
  Array.from(srcRoot.styleSheets).forEach((sheet) => {
    try {
      const rules = Array.from(sheet.cssRules || []).map((r) => r.cssText).join('\n');
      if (rules) chunks.push(sanitizeCssRulesForSvg(rules));
    } catch {
      // Skip cross-origin stylesheet after isolation check; computed inline fallbacks remain intact.
    }
  });
  if (chunks.length === 0) return;
  const styleEl = srcRoot.createElement('style');
  styleEl.setAttribute('data-inlined', 'true');
  styleEl.textContent = chunks.join('\n');
  cloneRoot.insertBefore(styleEl, cloneRoot.firstChild);
}

export function substituteCanvasBitmaps(srcBody: HTMLElement, cloneRoot: HTMLElement): void {
  const srcCanvases = Array.from(srcBody.querySelectorAll('canvas'));
  const cloneCanvases = Array.from(cloneRoot.querySelectorAll('canvas'));
  srcCanvases.forEach((canvas, idx) => {
    const target = cloneCanvases[idx];
    if (!target || canvas.width === 0 || canvas.height === 0) return;
    try {
      const img = document.createElement('img');
      img.src = canvas.toDataURL('image/png');
      img.width = canvas.width;
      img.height = canvas.height;
      img.setAttribute('style', target.getAttribute('style') || '');
      img.setAttribute('data-canvas-clone', 'true');
      target.replaceWith(img);
    } catch {
      target.setAttribute('data-canvas-tainted', 'true');
    }
  });
}

export function syncFormElements(srcBody: HTMLElement, cloneRoot: HTMLElement): void {
  const srcInputs = Array.from(srcBody.querySelectorAll('input, textarea, select'));
  const cloneInputs = Array.from(cloneRoot.querySelectorAll('input, textarea, select'));
  srcInputs.forEach((el, idx) => {
    const target = cloneInputs[idx];
    if (!target) return;
    if (el instanceof HTMLInputElement && target instanceof HTMLInputElement) {
      if (el.type === 'checkbox' || el.type === 'radio') {
        if (el.checked) target.setAttribute('checked', 'checked');
        else target.removeAttribute('checked');
      } else {
        target.setAttribute('value', el.value);
      }
      return;
    }
    if (el instanceof HTMLTextAreaElement && target instanceof HTMLTextAreaElement) {
      target.textContent = el.value;
      return;
    }
    if (el instanceof HTMLSelectElement && target instanceof HTMLSelectElement) {
      Array.from(target.options).forEach((opt, optIdx) => {
        if (optIdx === el.selectedIndex) opt.setAttribute('selected', 'selected');
        else opt.removeAttribute('selected');
      });
    }
  });
}

export async function sanitizeImagesForSvg(cloneRoot: HTMLElement): Promise<void> {
  const imgs = Array.from(cloneRoot.querySelectorAll('img'));
  await Promise.all(imgs.map(async (img) => {
    const src = img.getAttribute('src') || '';
    if (!src || src.startsWith('data:')) return;
    const isRemote = src.startsWith('http://') || src.startsWith('https://');
    if (!isRemote) return;
    try {
      const resp = await fetch(src, { mode: 'cors' });
      if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
      const blob = await resp.blob();
      const dataUrl = await blobToDataUrl(blob);
      img.setAttribute('src', dataUrl);
    } catch {
      img.removeAttribute('src');
      img.setAttribute('alt', `[external-image-omitted: ${src.slice(0, 48)}]`);
    }
  }));
}

function blobToDataUrl(blob: Blob): Promise<string> {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(String(reader.result || ''));
    reader.onerror = () => reject(new Error('FileReader conversion failed'));
    reader.readAsDataURL(blob);
  });
}

export function captureViewportCanvasFallback(
  width: number,
  height: number,
  windowWidth: number,
  windowHeight: number,
  coordinates?: { x: number; y: number } | null,
): { dataUrl: string; width: number; height: number } | null {
  if (typeof document === 'undefined') return null;
  const w = Math.max(320, Math.min(width, 1920));
  const h = Math.max(200, Math.min(height, 1080));
  const canvas = document.createElement('canvas');
  canvas.width = w;
  canvas.height = h;
  const ctx = canvas.getContext('2d');
  if (!ctx) return null;
  ctx.fillStyle = '#0c0d12';
  ctx.fillRect(0, 0, w, h);
  ctx.fillStyle = '#94a3b8';
  ctx.font = 'bold 14px monospace';
  ctx.fillText('Viewport Canvas Fallback Snapshot', 24, 36);
  if (coordinates) {
    const rx = Math.round((coordinates.x / Math.max(1, windowWidth)) * w);
    const ry = Math.round((coordinates.y / Math.max(1, windowHeight)) * h);
    ctx.strokeStyle = '#ef4444';
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.arc(rx, ry, 16, 0, Math.PI * 2);
    ctx.stroke();
  }
  return { dataUrl: canvas.toDataURL('image/png'), width: w, height: h };
}
```

---

## 5. Event Explorer (4-Tier Hierarchy & Before/After Preview)

### 5.1 Layout & Splitter Invariant

- Left pane: Step timeline table (`[data-step-row="${stepNumber}"]`).
- Splitter: Fixed `w-1.5` (`6px`) vertical divider. Hover width expansion (`hover:w-2`) is strictly prohibited.
- Right pane: 4-tier vertical inspector:
  1. **Tier 1: Backend Trace** — IPC/HTTP command, `interceptedSafeInvoke` handler, `sourceFile:lineNumber`, `durationMs`, caller source.
  2. **Tier 2: Visual Snapshot** — `[ Before ]` | `[ After ]` toggle pill, `#ef4444` 32px locator ring overlaid at `(clientX, clientY)`, relative disk path copy button, and click-to-zoom Lightbox. Closing the Lightbox MUST restore focus to `[data-step-row="${activeStepNumber}"]` (failure emits `18259`).
  3. **Tier 3: DOM Context** — Tag, `targetSelector`, `targetXpath`, sanitized `domContext` (`<= 1024` chars), and Presentation Smart Fix copy button ([`006-presentation-lightweight-mode-spec.md`](./006-presentation-lightweight-mode-spec.md)).
  4. **Tier 4: Raw JSON Telemetry** — Monospace syntax-highlighted `step_event.json` with one-click copy.

### 5.2 Complete Copyable Explorer Split-Pane & Lightbox Focus Restore Reference

```tsx
// src/components/recorder/EventExplorerModal.tsx + EventTimelinePane.tsx + EventSnapshotPreview.tsx
export function clampLeftWidth(rawWidth: number): number {
  return Math.max(220, Math.min(620, Math.round(rawWidth)));
}

export function TimelineDivider({ isDragging, onMouseDown, onDoubleClick }: {
  isDragging: boolean;
  onMouseDown: (e: React.MouseEvent) => void;
  onDoubleClick: () => void;
}): React.JSX.Element {
  return (
    <div
      role="separator"
      aria-orientation="vertical"
      aria-label="Resize panel divider"
      onMouseDown={onMouseDown}
      onDoubleClick={onDoubleClick}
      className={
        `w-1.5 z-20 cursor-col-resize select-none shrink-0 flex items-center justify-center transition-colors duration-300 ` +
        (isDragging ? 'bg-cyan-500 shadow-[0_0_8px_rgba(6,182,212,0.8)]' : 'bg-[#1e2430] hover:bg-cyan-500/60')
      }
    >
      <div className="w-0.5 h-8 rounded-full bg-zinc-600" />
    </div>
  );
}

export function restoreTimelineRowFocus(activeStepNumber: number): boolean {
  const row = document.querySelector<HTMLElement>(`[data-step-row="${activeStepNumber}"]`);
  if (!row) return false;
  requestAnimationFrame(() => row.focus());
  return true;
}
```

- **Timeline Row Binding:** Every timeline row MUST render `data-step-row={event.stepNumber || index + 1}` and `tabIndex={0}` so keyboard navigation and Lightbox close restoration always land on the active step (`BUG-18259` if selector misses).
- **Before / After Screenshot Resolver Order:**
  1. In-memory LRU PNG cache (`screenshot-cache.ts` keyed by `sessionId + shotId + phase`)
  2. Backend byte IPC (`read_bug_screenshot_bytes(targetPath)`) converted via `bytesToPngDataUrl`
  3. Backend base64 fallback (`read_image_as_base64(targetPath)`)
  4. `SnapshotUnavailableCard` displaying repo-relative path and recording `trackWarning` (`No Silent Errors`).

---

## 6. Previous Bugs Modal & Replay Spotlight Overlay

### 6.1 Previous Bugs Modal

- Lists persisted records from `bugs.db` merged with offline `cat:recorder:offline_sessions`.
- Supports filtering by `status` (`recorded`, `triaged`, `in_progress`, `fixed`, `verified`, `closed`, `reopened`) and `severity`.
- Row actions: **Inspect** (opens Event Explorer), **Export ZIP**, **Export Presentation HTML (`report.html`)**, **Copy AI Prompt (V6 / V7 / Smart Fix)**, **Replay**.

### 6.2 Replay Spotlight Overlay & Multi-Speed Playback (`0.5x`, `1x`, `2x`, `4x`)

- Renders a fixed `z-[10050]` semi-transparent backdrop (`rgba(2, 6, 23, 0.72)`) with a rectangular cutout (`clip-path` or 4-quadrant mask) highlighting `targetSelector` / `targetXpath`.
- Displays step badge (`Step 4 / 12`), action directive (`formatHumanActionInstruction`), speed selector (`0.5x`, `1x`, `2x`, `4x`), and transport controls (`Prev`, `Play`, `Pause`, `Next`, `Abort`).
- **Missing Element Fallback**: If `document.querySelector(targetSelector)` and XPath lookup both return `null` within `3000ms`, pause replay, display a non-blocking warning banner with the missing selector, and allow the user to **Skip Step** or **Abort** (never crash silently).

```typescript
export type ReplaySpeedType = 0.5 | 1 | 2 | 4;

export const REPLAY_SPEED_OPTIONS: ReadonlyArray<{ value: ReplaySpeedType; label: string }> = [
  { value: 0.5, label: '0.5x' },
  { value: 1, label: '1x' },
  { value: 2, label: '2x' },
  { value: 4, label: '4x' },
];

export const DEFAULT_REPLAY_SPEED: ReplaySpeedType = 1;
const MIN_REPLAY_STEP_DELAY_MS = 50;

/** Computes time-scaled step delay for 0.5x, 1x, 2x, and 4x replay speeds. */
export function computeReplayStepDelayMs(rawDurationMs: number, speed: ReplaySpeedType): number {
  const safeDuration = rawDurationMs > 0 ? rawDurationMs : 400;
  return Math.max(MIN_REPLAY_STEP_DELAY_MS, Math.round(safeDuration / speed));
}
```

### 6.3 Complete Copyable `PreviousBugsModal` & `BugReplayOverlay` Component Contracts

```tsx
// PreviousBugsModal.tsx: searchable archive with Escape/backdrop close + Prune Noisy + Clear All
export function PreviousBugsModalHeaderShell({ sessionCount, onPruneNoisy, onClearAll, onClose }: {
  sessionCount: number;
  onPruneNoisy: () => void;
  onClearAll: () => void;
  onClose: () => void;
}): React.JSX.Element {
  return (
    <div className="flex items-center justify-between px-4 py-2.5 border-b border-[#1e2430] bg-[#101218]">
      <div className="flex items-center gap-2">
        <span className="text-xs font-bold text-zinc-100">Previous Bug Sessions</span>
        <span className="px-1.5 py-0.5 rounded-full text-[10px] font-mono bg-cyan-500/15 text-cyan-300">{sessionCount}</span>
      </div>
      <div className="inline-flex items-center rounded-full border border-[#1e2430] bg-[#0c0d12] divide-x divide-[#1e2430] overflow-hidden">
        <button type="button" onClick={onPruneNoisy} className="px-2.5 py-1 text-[10.5px] text-amber-300 hover:bg-amber-500/15 cursor-pointer">Prune Noisy</button>
        <button type="button" onClick={onClearAll} className="px-2.5 py-1 text-[10.5px] text-rose-300 hover:bg-rose-500/15 cursor-pointer">Clear All</button>
        <button type="button" onClick={onClose} aria-label="Close Previous Bugs Modal" className="px-2.5 py-1 text-[10.5px] text-zinc-400 hover:text-white cursor-pointer">Close</button>
      </div>
    </div>
  );
}

// BugReplayOverlay.tsx: deterministic target wait + 3000ms Missing-Element Fallback
export async function waitForTargetElement(selector: string, xpath: string, timeoutMs = 3000): Promise<HTMLElement | null> {
  const deadline = Date.now() + timeoutMs;
  while (Date.now() < deadline) {
    const byCss = selector ? document.querySelector<HTMLElement>(selector) : null;
    if (byCss) return byCss;
    const byXpath = xpath
      ? (document.evaluate(xpath, document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue as HTMLElement | null)
      : null;
    if (byXpath) return byXpath;
    await new Promise((r) => setTimeout(r, 100));
  }
  return null;
}
```

- **Missing-Element Fallback Gate:** If `waitForTargetElement(selector, xpath, 3000)` returns `null`, `BugReplayOverlay` MUST pause auto-advance, display `Step target unavailable after 3000ms (BUG-18253)` with two explicit buttons (`[ Skip Step ]` advancing `stepReplay(1)` and `[ Abort Replay ]` invoking `stopReplay()`), and record a warning via `trackWarning`.
- **Spotlight Layering:** Spotlight pulse sits at `z-[10090]` (`pointer-events-none`) centered at finite `(coords.x, coords.y)`, while the floating controller pill sits at `z-[10085]`.

---

## 7. Frontend Implementation Checklist

- [ ] HUD renders with `rounded-[6px]`, `overflow-visible`, `8px` viewport resize clamping, and `data-recorder-hud="true"` + `data-audit-ignore="true"`.
- [ ] `MonotonicRecordingTimer` excludes paused duration and emits `MM:SS`.
- [ ] `DomEventInterceptor` captures `click`, `input`, `navigation`, `error`, `roi`, `hover`, and `note` with sensitive input redaction.
- [ ] `interceptedSafeInvoke` attributes `command`, `handler`, `sourceFile`, `lineNumber`, `durationMs`, and routes failures via error callback.
- [ ] `RamScreenshotCache` bounds memory to `100` entries keyed by `${stepId}:before|after`.
- [ ] Replay Spotlight supports speeds `0.5x`, `1x`, `2x`, and `4x` with 3000ms missing-element fallback.

---

## 8. Cross-References

| Document | Purpose |
| :--- | :--- |
| [001-bug-record-schema-spec.md](./001-bug-record-schema-spec.md) | SQLite schema, `hover`/`note` event types, redaction, `18250`–`18260` |
| [002-recording-pipeline-spec.md](./002-recording-pipeline-spec.md) | 3-stage pipeline, 10-step `<foreignObject>` sanitizer, HUD/Explorer rules |
| [003-blind-readiness-audit-spec.md](./003-blind-readiness-audit-spec.md) | Blind-readiness rubric & G1–G9 gap resolutions |
| [005-cli-and-cross-stack-adapters-spec.md](./005-cli-and-cross-stack-adapters-spec.md) | `BACKEND_COMMAND_MAP`, hydration, CLI suite, Go/Python/PHP adapters |
| [006-presentation-lightweight-mode-spec.md](./006-presentation-lightweight-mode-spec.md) | 4/6/7-tier non-fabrication source, `methodName`, `xpath`, & `report.html` |
| [007-blind-ai-400-step-bug-recording-roadmap.md](./007-blind-ai-400-step-bug-recording-roadmap.md) | Granular 400-step Blind-AI roadmap |
| [008-bug-recording-checklists-and-gates.md](./008-bug-recording-checklists-and-gates.md) | Master checklists, `AC-BUG-001..012`, and verification gates |
| [Notifications Subsystem](../05-notifications/readme.md) | Toast deck & `ErrorModal` escalation |
