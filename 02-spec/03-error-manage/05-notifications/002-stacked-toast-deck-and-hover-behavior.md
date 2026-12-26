# Stacked Toast Deck & Hover Behavior Specification

**Version:** 4.0.0
**Updated:** 2026-11-29
**Status:** Active
**Confidence:** Production-Ready
**Scope:** Floating toast deck geometry (`MAX_VISIBLE_TOASTS = 3`), collapsed/expanded transitions, hover card highlighting & sibling dimming, `72px` pointer swipe-to-dismiss, `repeatCount`/`refreshSeq` coalescing, `@keyframes agm-toast-countdown`, top capsule, title parsing, and accessibility.

---

## 1. Deck Geometry & Stack Constants

The floating viewport renders via React Portal into `document.body` anchored at `bottom-5 right-5` (`z-[250000]`), allowing transient alerts to stay visible above `NotificationsModal` (`z-[99999]`) and `NotificationDetailModal` (`z-[100020]`) while yielding to `ErrorModal` (`z-[999999]`).

| Constant | Canonical Value | Purpose |
| :--- | :--- | :--- |
| `MAX_VISIBLE_TOASTS` | `3` | Maximum simultaneously rendered cards (`items.slice(0, 3)`) |
| `DEFAULT_TOAST_DURATION_MS` | `4000` | Standard auto-dismiss TTL (`0` = sticky until dismissed) |
| `SWIPE_DISMISS_PX` | `72` | Minimum horizontal rightward pointer travel (`dx >= 72`) to dismiss |
| `EXIT_ANIMATION_MS` | `200` | Slide-out fade duration before unmounting a dismissed toast |
| `RECENT_ERROR_WINDOW_MS` | `5000` | Correlation window for `Details` escalation to `ErrorModal` |
| `MAX_SPLIT_TITLE_LEN` | `48` | Maximum prefix length before colon/dash split falls back to default title |
| `TIME_TICK_MS` | `10000` | Interval for refreshing relative labels (`Just now`, `12s ago`, `1 min ago`) |

### Collapsed vs. Expanded Stack Physics

| Deck State | Wrapper Spacing | Card Index `0` (Front) | Card Index `1` | Card Index `2` |
| :--- | :--- | :--- | :--- | :--- |
| **Collapsed (`visibleCount >= 2 && !isDeckExpanded`)** | `-space-y-12` | `scale-100 opacity-100 z-[30]` | `scale-[0.985] opacity-95 z-[20]` | `scale-[0.97] opacity-90 z-[10]` |
| **Expanded (`isDeckExpanded === true`)** | `gap-1.5` | `scale-100 opacity-100 z-[30]` | `scale-100 opacity-100 z-[30]` | `scale-100 opacity-100 z-[30]` |
| **Hovered Card (`isHoveredCard === true`)** | `gap-1.5` | `scale-[1.01] z-40 ring-1 ring-white/25 bg-[#19191d] border-white/25 opacity-100` | — | — |
| **Non-Hovered Sibling (`hasOtherHovered === true`)** | `gap-1.5` | — | `opacity-85` | `opacity-85` |

---

## 2. Hover Pause, Individual Card Pick & Sibling Dimming

1. **Deck Expansion & Timer Pause (`isDeckPaused`):**
   - Entering the deck wrapper via `onMouseEnter` or keyboard focus (`onFocusCapture`) sets `isDeckExpanded = true` and passes `isDeckPaused={isDeckExpanded}` to every card.
   - `onMouseLeave` or `onBlurCapture` (checking `!e.currentTarget.contains(e.relatedTarget as Node | null)`) collapses the deck and clears `hoveredToastId = null`.
   - Individual cards also maintain local `isPaused` on hover/focus/drag so `isEffectivePaused = isPaused || isDeckPaused` freezes BOTH the `setTimeout` dismiss timer (preserving `remainingMsRef`) AND the CSS countdown bar (`animationPlayState: 'paused'`).
2. **Individual Card Highlight & Sibling Dimming:**
   - Hovering or focusing card `id` calls `onHoverChange(id, true)` (`hoveredToastId = id`).
   - The active card elevates to `scale-[1.01] z-40 ring-1 ring-white/25 bg-[#19191d] border-white/25 shadow-2xl`.
   - Every sibling card receives `hasOtherHovered = true`, dimming to `opacity-85` for immediate visual focus.

---

## 3. Pointer Swipe-to-Dismiss (`72px`), Coalescing & Top Capsule

### 3.1 Full Pointer Drag Lifecycle (Bug-Free Contract)

A toast card MUST bind all four pointer handlers (`onPointerDown`, `onPointerMove`, `onPointerUp`, `onPointerCancel`) on its outer container:
1. **`onPointerDown`:** Ignore non-primary clicks (`e.button !== 0`) and interactive child controls (`(e.target as HTMLElement | null)?.closest?.('button, a')`). Record `dragStartXRef.current = e.clientX`, set `isDragging = true`, and pause countdown (`isPaused = true`).
2. **`onPointerMove`:** While `isDragging` is true, compute `dx = Math.max(0, e.clientX - dragStartXRef.current)` (clamped rightward only). Apply inline `transform: translateX(${dx}px)` and `opacity: Math.max(0.25, 1 - dx / 160)` with `transition-none` so drag tracking stays 1:1 with zero transition lag.
3. **`onPointerUp` / `onPointerCancel`:** If `dragOffsetX >= 72`, invoke `triggerDismiss()`. Otherwise reset `isDragging = false`, `dragOffsetX = 0`, and `isPaused = false`, snapping smoothly back to `translateX(0)`.

### 3.2 Coalescing (`repeatCount` + `refreshSeq`)

When `enqueueOrCoalesceToastItem(prev, next)` receives an active notification without a custom `action` matching an existing non-action toast (`item.type === next.type && item.message === next.message && !item.action`):
- Reuse the existing toast's stable `id` (no duplicate card spawned).
- Increment `repeatCount = item.repeatCount + 1` (renders `×N` tabular badge).
- Increment `refreshSeq = item.refreshSeq + 1` and bind `key={refreshSeq}` to the `.agm-toast-progress` bar so `@keyframes agm-toast-countdown` cleanly resets from `100%` width back down to `0%`.
- Reset `remainingMsRef.current = duration` and update `createdAt` + `entry`.

### 3.3 Top Segmented Capsule

Rendered directly above the stack whenever `toasts.length > 0` inside `bg-[#121214]/[0.96] border border-white/[0.09] divide-x divide-white/[0.08] rounded-full shadow-lg pointer-events-auto`:
- **`All Notifications` + Counter Pill:** Opens `NotificationsModal` (`useNotificationStore.getState().openModal()`); displays `unreadCount > 0 ? unreadCount : Math.max(totalActiveCount, toasts.length)`.
- **`+N more` Indicator:** Appears only when `toasts.length > MAX_VISIBLE_TOASTS`, displaying `+(toasts.length - 3) more` and clicking through to `NotificationsModal`.
- **`Clear` Button:** Calls `clearActiveToasts()` (`setToasts([])`, collapses deck, resets hover state).

---

## 4. Title Colon/Dash Parsing & Accessibility

### 4.1 `parseToastContent` (`MAX_SPLIT_TITLE_LEN = 48`)

1. If an explicit non-empty `title` is supplied, return `{ title: explicitTitle.trim(), body: cleanMessage }`.
2. Otherwise try splitting on `': '` first (keeping original body casing), then `' — '` (capitalizing first character of body).
3. Reject prefixes shorter than `2` chars, longer than `48` chars (`MAX_SPLIT_TITLE_LEN`), missing alphabetic characters, single-letter Windows drive prefixes, or URL schemes (`http:` / `https:`).
4. Fallback title uses `TOAST_VARIANTS[type].defaultTitle` (`Success`, `Error`, `Warning`, `Notification`).

### 4.2 Accessibility (`role="alert"` | `role="status"`)

- `type === 'error'`: `role="alert"` and `aria-live="assertive"` so screen readers announce urgent failures immediately.
- `type === 'success' | 'info' | 'warning'`: `role="status"` and `aria-live="polite"`.
- Always set `aria-atomic="true"`, `data-stack-index`, `data-stack-total`, descriptive `aria-label` on `Details` / `Close`, and respect `@media (prefers-reduced-motion: reduce)`.

---

## 5. Bug-Free CSS & TypeScript Reference Implementation

### 5.1 Countdown Keyframes (`src/App.css`)

```css
@keyframes agm-toast-countdown {
  from {
    transform: scaleX(1);
  }
  to {
    transform: scaleX(0);
  }
}

.agm-toast-progress {
  animation-name: agm-toast-countdown;
  animation-timing-function: linear;
  animation-fill-mode: forwards;
  will-change: transform;
}

@media (prefers-reduced-motion: reduce) {
  .agm-toast-progress {
    animation-duration: 0.01ms !important;
  }
}
```

### 5.2 Helpers & Lifecycle Hook (`src/components/common/toastHelpers.ts`)

```ts
import { AlertTriangle, CheckCircle2, Info, XOctagon } from 'lucide-react';
import { useCallback, useEffect, useRef, useState, type ComponentType, type CSSProperties } from 'react';
import { useErrorStore, type CapturedError } from '../../stores/error-store';
import type { NotificationCategoryType, NotificationEntry } from '../../types/notifications';

export type ToastType = 'success' | 'error' | 'info' | 'warning';

export interface ToastAction {
  label: string;
  onClick: () => void;
}

export interface ToastItem {
  id: string;
  title?: string;
  message: string;
  type: ToastType;
  duration?: number;
  createdAt: number;
  repeatCount: number;
  refreshSeq: number;
  action?: ToastAction;
  category?: NotificationCategoryType;
  instanceId?: string;
  instanceName?: string;
  isSkipPersist?: boolean;
  entry?: NotificationEntry;
}

export const MAX_VISIBLE_TOASTS = 3;
export const DEFAULT_TOAST_DURATION_MS = 4000;
export const MAX_SPLIT_TITLE_LEN = 48;
export const RECENT_ERROR_WINDOW_MS = 5000;
export const EXIT_ANIMATION_MS = 200;
export const SWIPE_DISMISS_PX = 72;
export const TIME_TICK_MS = 10000;

export const TOAST_VARIANTS: Record<
  ToastType,
  {
    icon: ComponentType<{ className?: string; strokeWidth?: number; 'aria-hidden'?: boolean | 'true' | 'false' }>;
    iconBoxClass: string;
    iconClass: string;
    barClass: string;
    defaultTitle: string;
  }
> = {
  success: {
    icon: CheckCircle2,
    iconBoxClass: 'bg-emerald-500/[0.12] border-emerald-500/25',
    iconClass: 'w-[18px] h-[18px] text-emerald-400',
    barClass: 'bg-emerald-400/85',
    defaultTitle: 'Success',
  },
  error: {
    icon: XOctagon,
    iconBoxClass: 'bg-rose-500/[0.12] border-rose-500/25',
    iconClass: 'w-[18px] h-[18px] text-rose-400',
    barClass: 'bg-rose-400/85',
    defaultTitle: 'Error',
  },
  warning: {
    icon: AlertTriangle,
    iconBoxClass: 'bg-amber-500/[0.12] border-amber-500/25',
    iconClass: 'w-[18px] h-[18px] text-amber-400',
    barClass: 'bg-amber-400/85',
    defaultTitle: 'Warning',
  },
  info: {
    icon: Info,
    iconBoxClass: 'bg-sky-500/[0.12] border-sky-500/25',
    iconClass: 'w-[18px] h-[18px] text-sky-400',
    barClass: 'bg-sky-400/85',
    defaultTitle: 'Notification',
  },
};

function trySplitBySeparator(
  text: string,
  separator: string,
  shouldCapitalizeBody: boolean,
): { title: string; body: string } | null {
  const idx = text.indexOf(separator);
  if (idx < 2 || idx > MAX_SPLIT_TITLE_LEN) return null;
  const prefix = text.slice(0, idx).trim();
  const rest = text.slice(idx + separator.length).trim();
  if (!/[a-zA-Z]/.test(prefix) || !rest) return null;
  if (/^https?$/i.test(prefix) || /^[a-zA-Z]$/.test(prefix)) return null;
  const body = shouldCapitalizeBody ? `${rest.charAt(0).toUpperCase()}${rest.slice(1)}` : rest;
  return { title: prefix, body };
}

export function parseToastContent(
  rawMessage: string,
  type: ToastType,
  explicitTitle?: string,
): { title: string; body: string } {
  const cleanMessage = String(rawMessage ?? '').trim();
  const cleanTitle = typeof explicitTitle === 'string' ? explicitTitle.trim() : '';
  if (cleanTitle) return { title: cleanTitle, body: cleanMessage };
  const colonSplit = trySplitBySeparator(cleanMessage, ': ', false);
  if (colonSplit) return colonSplit;
  const dashSplit = trySplitBySeparator(cleanMessage, ' — ', true);
  if (dashSplit) return dashSplit;
  return { title: TOAST_VARIANTS[type].defaultTitle, body: cleanMessage };
}

export function enqueueOrCoalesceToastItem(prev: ToastItem[], next: ToastItem): ToastItem[] {
  if (next.action) return [...prev, next];
  const matchIdx = prev.findIndex((item) => item.type === next.type && item.message === next.message && !item.action);
  if (matchIdx === -1) return [...prev, next];
  return prev.map((item, idx) =>
    idx !== matchIdx
      ? item
      : {
          ...item,
          createdAt: next.createdAt,
          duration: next.duration,
          repeatCount: item.repeatCount + 1,
          refreshSeq: item.refreshSeq + 1,
          entry: next.entry ?? item.entry,
        },
  );
}

export function getToastDeckWrapperClass(visibleCount: number, isDeckExpanded: boolean): string {
  const base = 'flex flex-col items-end pointer-events-auto transition-all duration-200 ease-out';
  return visibleCount >= 2 && !isDeckExpanded ? `${base} -space-y-12` : `${base} gap-1.5`;
}

export function getToastCardDeckClass(params: {
  stackIndex: number;
  isDeckStacked: boolean;
  isDeckExpanded: boolean;
  isHoveredCard: boolean;
  hasOtherHovered: boolean;
}): string {
  if (params.isHoveredCard) {
    return 'bg-[#19191d] border-white/25 ring-1 ring-white/25 shadow-2xl scale-[1.01] z-40 opacity-100';
  }
  const baseSurface = 'bg-[#121214]/[0.98] border-white/[0.09]';
  const dimOther = params.hasOtherHovered ? 'opacity-85' : '';
  if (params.isDeckStacked && !params.isDeckExpanded) {
    if (params.stackIndex === 0) return `${baseSurface} z-[30] scale-100 opacity-100`;
    if (params.stackIndex === 1) return `${baseSurface} z-[20] scale-[0.985] opacity-95`;
    return `${baseSurface} z-[10] scale-[0.97] opacity-90`;
  }
  return `${baseSurface} z-[30] scale-100 ${dimOther || 'opacity-100'}`;
}

export function computeToastTransformStyle(isDragging: boolean, dragOffsetX: number): CSSProperties | undefined {
  if (!isDragging || dragOffsetX <= 0) return undefined;
  return { transform: `translateX(${dragOffsetX}px)`, opacity: Math.max(0.25, 1 - dragOffsetX / 160) };
}

export function getToastTransitionClasses(isVisible: boolean, isExiting: boolean, isDragging: boolean): string {
  if (isDragging) return 'transition-none';
  const base = 'transition-[opacity,transform,box-shadow,background-color,border-color] duration-200 ease-out';
  if (isExiting) return `${base} opacity-0 translate-x-5 scale-[0.98]`;
  if (isVisible) return `${base} translate-y-0`;
  return `${base} opacity-0 translate-y-3 scale-[0.98]`;
}

export function resolveRecentErrorForToast(type: ToastType, nowMs: number = Date.now()): CapturedError | null {
  if (type !== 'error') return null;
  const latest = useErrorStore.getState().recentErrors[0];
  if (!latest) return null;
  const createdMs = Date.parse(latest.createdAt);
  if (!Number.isFinite(createdMs) || nowMs - createdMs > RECENT_ERROR_WINDOW_MS) return null;
  return latest;
}

export function formatToastRelativeTime(createdAtMs: number, nowMs: number = Date.now()): string {
  const diffSecs = Math.max(0, Math.floor((nowMs - createdAtMs) / 1000));
  if (diffSecs < 10) return 'Just now';
  if (diffSecs < 60) return `${diffSecs}s ago`;
  const mins = Math.floor(diffSecs / 60);
  if (mins === 1) return '1 min ago';
  if (mins < 60) return `${mins} mins ago`;
  return `${Math.floor(mins / 60)}h ago`;
}

export function useToastLifecycle(params: {
  id: string;
  duration: number;
  createdAt: number;
  refreshSeq: number;
  isDeckPaused: boolean;
  onClose: (id: string) => void;
}) {
  const [isVisible, setIsVisible] = useState(false);
  const [isExiting, setIsExiting] = useState(false);
  const [isPaused, setIsPaused] = useState(false);
  const [isDragging, setIsDragging] = useState(false);
  const [dragOffsetX, setDragOffsetX] = useState(0);
  const [nowMs, setNowMs] = useState(() => params.createdAt);
  const isDismissedRef = useRef(false);
  const remainingMsRef = useRef(params.duration);
  const startedAtRef = useRef<number | null>(null);
  const dismissTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const exitTimerRef = useRef<ReturnType<typeof setTimeout> | null>(null);
  const dragStartXRef = useRef(0);
  const isEffectivePaused = isPaused || params.isDeckPaused;

  const triggerDismiss = useCallback(() => {
    if (isDismissedRef.current) return;
    isDismissedRef.current = true;
    setIsExiting(true);
    setIsVisible(false);
    exitTimerRef.current = setTimeout(() => params.onClose(params.id), EXIT_ANIMATION_MS);
  }, [params.id, params.onClose]);

  useEffect(() => {
    if (typeof requestAnimationFrame !== 'function') {
      setIsVisible(true);
      return undefined;
    }
    const rafId = requestAnimationFrame(() => setIsVisible(true));
    return () => cancelAnimationFrame(rafId);
  }, []);

  useEffect(() => { remainingMsRef.current = params.duration; }, [params.duration, params.refreshSeq]);
  useEffect(() => () => { if (exitTimerRef.current) clearTimeout(exitTimerRef.current); }, []);
  useEffect(() => {
    const ticker = setInterval(() => setNowMs(Date.now()), TIME_TICK_MS);
    return () => clearInterval(ticker);
  }, []);

  useEffect(() => {
    if (params.duration <= 0 || isEffectivePaused || isExiting) return undefined;
    if (remainingMsRef.current <= 0) {
      triggerDismiss();
      return undefined;
    }
    startedAtRef.current = Date.now();
    dismissTimerRef.current = setTimeout(triggerDismiss, remainingMsRef.current);
    return () => {
      if (dismissTimerRef.current) {
        clearTimeout(dismissTimerRef.current);
        dismissTimerRef.current = null;
      }
      if (startedAtRef.current !== null) {
        remainingMsRef.current = Math.max(0, remainingMsRef.current - (Date.now() - startedAtRef.current));
        startedAtRef.current = null;
      }
    };
  }, [params.duration, isEffectivePaused, isExiting, params.refreshSeq, triggerDismiss]);

  const handlePointerDown = (e: React.PointerEvent<HTMLDivElement>) => {
    if (e.button !== 0 || (e.target as HTMLElement | null)?.closest?.('button, a')) return;
    dragStartXRef.current = e.clientX;
    setIsDragging(true);
    setIsPaused(true);
  };

  const handlePointerMove = (e: React.PointerEvent<HTMLDivElement>) => {
    if (isDragging) setDragOffsetX(Math.max(0, e.clientX - dragStartXRef.current));
  };

  const handlePointerEnd = () => {
    if (!isDragging) return;
    const hasSwipedOut = dragOffsetX >= SWIPE_DISMISS_PX;
    setIsDragging(false);
    setDragOffsetX(0);
    setIsPaused(false);
    if (hasSwipedOut) triggerDismiss();
  };

  return {
    isVisible, isExiting, isDragging, dragOffsetX, nowMs, isEffectivePaused,
    setIsPaused, triggerDismiss, handlePointerDown, handlePointerMove, handlePointerEnd,
  };
}
```

### 5.3 `Toast.tsx` & `ToastContainer.tsx` (Bug-Free Deck Component)

```tsx
// src/components/common/Toast.tsx
import { X } from 'lucide-react';
import { useErrorStore } from '../../stores/error-store';
import { useNotificationStore } from '../../stores/useNotificationStore';
import type { NotificationCategoryType, NotificationEntry } from '../../types/notifications';
import {
  TOAST_VARIANTS,
  computeToastTransformStyle,
  formatToastRelativeTime,
  getToastCardDeckClass,
  getToastTransitionClasses,
  parseToastContent,
  resolveRecentErrorForToast,
  useToastLifecycle,
  type ToastAction,
  type ToastType,
} from './toastHelpers';

export interface ToastProps {
  id: string;
  title?: string;
  message: string;
  type: ToastType;
  duration?: number;
  createdAt?: number;
  repeatCount?: number;
  refreshSeq?: number;
  action?: ToastAction;
  category?: NotificationCategoryType;
  entry?: NotificationEntry;
  stackIndex?: number;
  stackTotal?: number;
  isDeckStacked?: boolean;
  isDeckExpanded?: boolean;
  isHoveredCard?: boolean;
  hasOtherHovered?: boolean;
  isDeckPaused?: boolean;
  onHoverChange?: (id: string, isHovered: boolean) => void;
  onPick?: (id: string) => void;
  onClose: (id: string) => void;
}

export function Toast(props: ToastProps) {
  const duration = props.duration ?? 4000;
  const createdAt = props.createdAt ?? Date.now();
  const repeatCount = props.repeatCount ?? 1;
  const refreshSeq = props.refreshSeq ?? 0;
  const life = useToastLifecycle({
    id: props.id, duration, createdAt, refreshSeq, isDeckPaused: Boolean(props.isDeckPaused), onClose: props.onClose,
  });
  const variant = TOAST_VARIANTS[props.type];
  const VariantIcon = variant.icon;
  const { title, body } = parseToastContent(props.message, props.type, props.title);
  const recentError = props.action ? null : resolveRecentErrorForToast(props.type, createdAt);
  const hasDetails = Boolean(
    props.action || props.onPick || recentError || repeatCount > 1 || props.entry?.hasAction || Boolean(props.entry?.description),
  );
  const deckClass = getToastCardDeckClass({
    stackIndex: props.stackIndex ?? 0,
    isDeckStacked: Boolean(props.isDeckStacked),
    isDeckExpanded: Boolean(props.isDeckExpanded),
    isHoveredCard: Boolean(props.isHoveredCard),
    hasOtherHovered: Boolean(props.hasOtherHovered),
  });

  const handleDetailsClick = () => {
    if (props.action) {
      try {
        props.action.onClick();
      } catch (err: unknown) {
        useErrorStore.getState().trackWarning(err, { source: 'Toast.handleDetailsClick', triggerAction: 'toast_action_click' });
      }
      life.triggerDismiss();
      return;
    }
    if (recentError) {
      useErrorStore.getState().openErrorModal(recentError, 'overview');
      life.triggerDismiss();
      return;
    }
    if (props.entry) {
      useNotificationStore.getState().openDetailModal(props.entry);
      return;
    }
    props.onPick?.(props.id);
  };

  return (
    <div
      role={props.type === 'error' ? 'alert' : 'status'}
      aria-live={props.type === 'error' ? 'assertive' : 'polite'}
      aria-atomic="true"
      data-stack-index={props.stackIndex ?? 0}
      data-stack-total={props.stackTotal ?? 1}
      onMouseEnter={() => { life.setIsPaused(true); props.onHoverChange?.(props.id, true); }}
      onMouseLeave={() => { if (!life.isDragging) life.setIsPaused(false); props.onHoverChange?.(props.id, false); }}
      onFocus={() => { life.setIsPaused(true); props.onHoverChange?.(props.id, true); }}
      onBlur={(e) => {
        if (!e.currentTarget.contains(e.relatedTarget as Node | null)) {
          life.setIsPaused(false);
          props.onHoverChange?.(props.id, false);
        }
      }}
      onPointerDown={life.handlePointerDown}
      onPointerMove={life.handlePointerMove}
      onPointerUp={life.handlePointerEnd}
      onPointerCancel={life.handlePointerEnd}
      style={computeToastTransformStyle(life.isDragging, life.dragOffsetX)}
      className={`relative overflow-hidden w-[380px] max-w-[calc(100vw-2.5rem)] rounded-2xl border p-3.5 text-zinc-100 select-none ${deckClass} ${getToastTransitionClasses(life.isVisible, life.isExiting, life.isDragging)}`}
    >
      <div className="flex items-start gap-2.5">
        <div className={`w-8 h-8 rounded-lg border flex items-center justify-center shrink-0 ${variant.iconBoxClass}`}>
          <VariantIcon className={variant.iconClass} strokeWidth={1.75} aria-hidden="true" />
        </div>
        <div className="flex-1 min-w-0">
          <div className="flex items-start justify-between gap-2">
            <div className="flex items-center flex-wrap gap-x-1.5 gap-y-0.5 min-w-0 pt-0.5">
              <p className="text-[13px] font-semibold text-zinc-50 leading-snug break-words">{title}</p>
              <span className="text-zinc-500 text-[11px]" aria-hidden="true">|</span>
              <span className="text-[11.5px] text-zinc-300 whitespace-nowrap">{formatToastRelativeTime(createdAt, life.nowMs)}</span>
              {repeatCount > 1 && <span className="px-1.5 py-0.2 rounded-md bg-white/[0.10] text-[10.5px] font-semibold text-zinc-200 tabular-nums">×{repeatCount}</span>}
            </div>
            <div className="flex items-center gap-1 shrink-0 -mr-1 -mt-0.5">
              {hasDetails && (
                <button type="button" onClick={handleDetailsClick} aria-label="Inspect notification details"
                  className="px-2 py-0.5 rounded-full text-[11px] font-semibold text-cyan-200 hover:text-cyan-100 bg-cyan-500/15 hover:bg-cyan-500/25 border border-cyan-500/30 cursor-pointer">
                  Details
                </button>
              )}
              <button type="button" onClick={life.triggerDismiss} aria-label="Close notification"
                className="p-1 rounded-lg text-zinc-300 hover:text-white hover:bg-white/[0.10] cursor-pointer">
                <X className="w-3.5 h-3.5" aria-hidden="true" />
              </button>
            </div>
          </div>
          {body && <p className="mt-1 text-[12.5px] leading-relaxed text-zinc-200 break-words line-clamp-2">{body}</p>}
        </div>
      </div>
      {duration > 0 && (
        <div className="absolute bottom-0 left-0 right-0 h-[3px] bg-white/[0.08]">
          <div key={refreshSeq} className={`h-full w-full origin-left ${variant.barClass} agm-toast-progress`}
            style={{ animationDuration: `${duration}ms`, animationPlayState: life.isEffectivePaused || life.isExiting ? 'paused' : 'running' }} />
        </div>
      )}
    </div>
  );
}
```

---

## 6. Checklist

- [ ] Enforce `MAX_VISIBLE_TOASTS = 3` and surface `+N more` in the top capsule whenever `toasts.length > 3`.
- [ ] Apply `-space-y-12` (`scale-100`, `scale-[0.985]`, `scale-[0.97]`) when collapsed and `gap-1.5` when expanded.
- [ ] Pause BOTH CSS `@keyframes agm-toast-countdown` and `setTimeout` dismiss timers while `isDeckPaused` or `isPaused` is true.
- [ ] Highlight hovered card (`scale-[1.01] z-40 ring-1 ring-white/25 bg-[#19191d]`) and dim siblings (`opacity-85`).
- [ ] Bind `onPointerDown`, `onPointerMove`, `onPointerUp`, and `onPointerCancel` for `72px` rightward swipe-to-dismiss.
- [ ] Coalesce identical bursts via `repeatCount` and `refreshSeq` (`key={refreshSeq}` on `.agm-toast-progress`).
- [ ] Split titles on `': '` and `' — '` with `MAX_SPLIT_TITLE_LEN = 48`, rejecting URL schemes (`http:`/`https:`) and drive letters.
- [ ] Set `role="alert"` (`aria-live="assertive"`) for `error` and `role="status"` (`aria-live="polite"`) for all other toast severities.

---

## Acceptance Criteria

- **Given** 5 active toasts pushed rapidly, **When** `ToastContainer` renders in collapsed state, **Then** exactly 3 cards mount with `data-stack-index` `0`, `1`, `2`, collapsed spacing `-space-y-12`, and a top capsule showing `All Notifications`, `+2 more`, and `Clear`.
- **Given** a toast dragged rightward by `>= 72px` (`pointerdown` -> `pointermove` -> `pointerup`), **When** released, **Then** `triggerDismiss()` fires and removes the toast; releasing at `< 72px` snaps `dragOffsetX` back to `0`.
- **Given** two identical `info` notifications emitted within the active window, **When** coalesced, **Then** only 1 toast renders with `repeatCount = 2` (`×2`) and `refreshSeq = 1`, restarting `@keyframes agm-toast-countdown`.
