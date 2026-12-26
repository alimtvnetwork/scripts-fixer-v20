# Perceived Speed, Skeletons & Reconciled Motion Catalog (`Plan 572`, `W05`–`W06`)

> **Additive Tier-2 Card (`<= 180` lines):** Companion to [`00-universal-ai-contract.md`](00-universal-ai-contract.md). Every animation obeys `@media (prefers-reduced-motion: reduce)`.

---

## 1. Six Perceived-Speed Patterns

| # | Pattern | Exact Engineering Contract |
| :-: | :--- | :--- |
| **1** | **Optimistic UI w/ Rollback** | Flip non-destructive state instantly before server reply. Snapshot previous state; on error, **revert quietly** + show concise toast with `Retry`. Never fake irreversible deletes. |
| **2** | **Shape-Matched Skeletons (`CLS = 0`)** | Match real geometry (circle = avatar, short bar = name, long lines = body). Reserve exact width/height (`CLS = 0`). Shimmer strictly **left-to-right**. |
| **3** | **Progressive LQIP Blur Preview** | Show **`1–2 KB` blurred placeholder** inside a fixed aspect-ratio box while the full image loads, then cross-fade `opacity: 0 -> 1` (`220ms`). |
| **4** | **Accelerating Progress Bar (`scaleX`)** | Animate with **`transform: scaleX()`** (`transform-origin: left`, never `width`). Start steady and finish crisply (peak-end perception). |
| **5** | **Background Pre-Upload / Pre-Fetch** | Start independent uploads/validation **while the user types**, so final submit feels instant. |
| **6** | **Live Work Counter (`tabular-nums`)** | Render monotonic stage progress (`"Scanning 74 / 105 repositories..."`) with `tabular-nums`, never a frozen spinner. |

---

## 2. ADOPTED Micro-Interactions Catalog (Spec `569` Compliant)

| Pattern | Trigger | Exact Spec |
| :--- | :--- | :--- |
| **Rolling `tabular-nums` Digits** | Counter / KPI change | Vertical roll inside fixed-width `overflow: hidden` slot (`220ms ease-out`). |
| **Staggered List Cascade** | Initial list load ONLY | `opacity: 0 -> 1`, **`70ms` stagger**, capped at first **`8` rows** (`<= 560ms` total). |
| **Card / Accordion Expand** | Disclosure click | `grid-template-rows: 0fr -> 1fr`, **`350ms cubic-bezier(0.22, 1, 0.36, 1)`** (never `height`). *(Plan 580 alignment: canonical duration is **`300ms cubic-bezier(0.4, 0, 0.2, 1)`** per `00-universal-ai-contract.md`.)* |
| **Submit -> Spinner -> Tick** | Primary async action | Lock width, inline spinner, crisp checkmark morph on resolve (`<= 300ms`). |
| **Circle-Then-Tick Success** | Completed task/modal | SVG `stroke-dashoffset` draws circle first, then check (`<= 420ms` total). |
| **Drag-to-Reorder Physics** | **Active pointer drag ONLY** | Lifts **`scale(1.05)`** + shadow; displaced siblings slide **`200ms ease-out`**. Never on `:hover`. |
| **Swipe-Away Dismiss** | **Active touch drag ONLY** | Follows finger up to **`12°`** tilt; flicks off past `72px` (`767ms` cap). |
| **Pull-to-Refresh Resistance** | Touch overscroll | Content translates at **`35%`** of finger travel (mobile touch views only). |
| **6 Stateful Alive Icons** | Discrete toggle click | Play/Pause morph; Download -> ring -> tick; Sun 8-rays -> Moon; Search -> `X`; Paper-plane arc; Lock shackle open. |

---

## 3. Explicitly BANNED Motion Patterns

| Banned Pattern | Why Banned | Approved Alternative |
| :--- | :--- | :--- |
| Hover `scale(1.02..1.05)` / `translateY(-2px)` | Causes jitter, blurs text, violates Spec `569` `transform: none`. | Color/border/surface shade (`<= 300ms`, `transform: none`). |
| Standard button press `scale(0.95)` / `1px` sink | Shifts hit edges, breaks stillness contract. | Instant background darken + crisp border (`<= 100ms`). |
| Bouncing / swinging notification bell | Distracting ambient motion. | Static icon + badge count (`fade-enter`). |
| Card 3D hover flip (`8%` lift) | Gimmick interfering with scannability. | Tab switch or slide-over drawer. |
| `animate-bounce` / `animate-pulse` on banners | Fails calm accessibility floor. | High-contrast static banner + single CTA. |
| `transition: all` / `.shine-sweep` | Unintended layout/font transitions & GPU churn. | Explicit properties (`background-color`, `border-color`, `color`, `opacity`). |

---

## 4. Binary Acceptance Gate
- Zero `transition: all`, zero `.shine-sweep`, zero hover `scale`/`translateY` in app UI.
- Skeletons use L->R shimmer and reserve exact geometry (`CLS = 0`).
- Counters use `tabular-nums`; progress bars use `transform: scaleX()`.
- All motion stops cleanly under `@media (prefers-reduced-motion: reduce)`.
