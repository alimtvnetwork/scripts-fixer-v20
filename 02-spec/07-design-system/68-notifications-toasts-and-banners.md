# Card 68: Unified 4-Tier Notifications, Toasts & Banners

- **Tier:** Tier-2 Component Card (read [`00-universal-ai-contract.md`](./00-universal-ai-contract.md) first)
- **Source Spec:** [`04-notifications-and-bug-recorder-media-truth-gate-spec.md`](../21-app/569-zero-friction-lf-universal-design-system-and-bug-media/04-notifications-and-bug-recorder-media-truth-gate-spec.md)

## 1. Tier 1 — Toast Deck (Dual Polarity)

1. **Default — Obsidian Dark Stacked Deck:**
   - Anchor `fixed bottom-5 right-5 z-[250000]`, `MAX_VISIBLE_TOASTS = 3`.
   - **Modal Auto-Recession:** When any blocking modal is open (`useHasActiveBlockingModal()`), drop to `z-[40]`, `opacity: 0.24`, `filter: grayscale(0.85) saturate(0.15)`, `pointer-events: none`.
   - Floating control bar above stack: `rounded-[4px] border border-[var(--ds-border)] bg-[#0B0E14] divide-x divide-white/[0.08]` housing `[Bell All (N) | +Q more | Clear]`.
   - Collapsed `-space-y-12` expands to `gap-1.5` on hover/focus (`isDeckPaused = true`, `animationPlayState: 'paused'`); right-swipe `>= 72px` dismisses.
   - Card (`380px`, `rounded-[4px]`, `px-3 py-2.5`): left `36x36px` icon well, `Ubuntu 14px` title, `13px` body, relative age, burst counter `×N`, right `[Details? | X]` capsule, bottom `2px` `scaleX` linear countdown bar.
2. **White-Over-Canvas Variant (`data-toast-surface="high-contrast-canvas"`):**
   - For dark vision/camera canvases (`cat-my`): `top-center offset={12} visibleToasts={1}`.
   - `#FFFFFF` bg, `#0F172A` ink, `border-l-4` severity stripe (`#16A34A` / `#DC2626` / `#D97706` / `#2563EB`), `rounded-[4px]`, shadow blur `<= 2px` (`0 1px 2px rgba(15,23,42,0.12)`).
   - **30s Error Deduplication:** Coalesce normalized `METHOD /path` or error code with `×N`, `[id: ...]`, `Copy details`, and `Retry`.
   - Durations: Success `4s`, Info `5s`, Warning `6s`, Actionable `8s`, Global Error `10s`.

## 2. Tiers 2–4 — MicroToast, Progress Banners & Emergency Bar

| Tier | Pattern |
| :--- | :--- |
| **Tier 2 — MicroToast** | Single-row pill (`px-3.5 py-2 rounded-[4px] border border-[var(--ds-border)] bg-[var(--ds-surface)]`), `6px` dot, `<= 8` words, hover pause |
| **Tier 3 — Shell Alert Banner** | Full-width below titlebar (`px-4 py-1.5 text-[13px] border-b`), rose/amber, `Dismiss` + 1 primary CTA |
| **Tier 3 — `BugSendProgressBanner`** | `rounded-[4px] border border-cyan-500/40 bg-[#0D1522] p-3`, live worker count, `h-2` **`scaleX()`** progress bar, up to `8` stage chips (`Queued`, `Packaging ZIP`, `Uploading`, `Verifying`, `Synced`, `Failed`) |
| **Tier 3 — `WorkerHealthBanner`** | Auto-hides when clipped (`useViewportSafe`), polls only while visible (`useVisibleInterval`), `Retry` / `Details` / `Dismiss` |
| **Tier 4 — Emergency Banner** | Full-width `role="alert"` (`bg-red-700 text-white px-4 py-1.5 font-mono text-[13px] z-[10000]`), white `Abort` pill, **static** (no bounce/pulse) |

## 3. DO / DO NOT Contract

| ✅ DO | ❌ DO NOT |
| :--- | :--- |
| Animate countdown/progress bars with `transform: scaleX()` | Animate `width` on progress bars |
| Recede toast deck to `z-[40]` while a modal is open | Cover modal Submit/Cancel buttons with toasts |
| Keep hover strictly `transform: none` | Apply `scale-[1.01]` on hovered toast cards |
| Keep Emergency banner calm static high-contrast red | Use `animate-bounce` or `animate-pulse` on error banners |
