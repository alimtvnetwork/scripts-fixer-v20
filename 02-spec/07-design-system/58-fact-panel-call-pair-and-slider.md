# Fact Panel, Headline Accent, Call Pair, and Slider

> **/goal** Show four facts as two rows of two, highlight one short phrase, and join two actions in one call pair.
> **/learn** Awansoft is the project at `src` under the Awansoft repo. The name is Awansoft. This file sits beside files `02` through `57`. Do not delete them.

Do not copy a person name, a clinic name, a country claim, or a sentence from a reference screen. Copy the structure.

---

## 1. Four facts, two per row

A fact panel is one dark panel on a light page. It holds exactly four cells. Each row holds two cells. The layout is `2×2`.

| Piece | Value |
| :--- | :--- |
| Count | `data-card-count="4"` and `data-card-layout="2x2"` |
| Columns | `2`. A row of four fails for this panel. |
| Panel fill | `#0d0e12` |
| Panel ink | `#ffffff` for the number |
| Kicker | One short label, `12px`, `#4ade80`, at most four words, no letter-spacing |
| Caption | `14px`, a muted light such as `#cbd5e1` |
| Radius | `16px` |

> **Radius-Scale Note (Plan 580 — Master Precedence):** For general app UI, follow the 3-step scale in [`00-universal-ai-contract.md`](./00-universal-ai-contract.md) (`4px` compact controls/toasts/badges, `8px` inputs/buttons/dropdowns, `12px` panels/columns/modals) and concentric nesting **`R_inner = max(0, R_outer - padding)`** (`16px` applies solely to onboarding choice cards and this dark fact panel).
| Divider | `1px` `#1e2432` between the four cells |
| Cell hover | `data-hover-kind="none"`; `transform: none` (do not translate, scale, or lift a fact cell on hover) |

The page beside the panel is a pale field (`#F4F8F5` or `#FFFFFF` / `#F8FAFC`, body ink `#13201B` from file `56`). The left side is one headline, one support line, and one quiet link. The right side is the panel. That is the focus: one claim, then two pairs of facts. A fifth cell fails. File `55` still allows one row of four for a short action row. A fact panel does not use that option.

A generic three-card icon grid in principles section 13 still fails. This panel is four numbers, not three icon cards.

---

## 2. One highlighted phrase

Highlight one phrase, two or three words. The rest of the headline stays the field ink. A second highlighted phrase in the same headline fails.

| Field | Body ink | Accent phrase |
| :--- | :--- | :--- |
| Pale page | `#13201B` | `#166534` |
| Black page | `#FFFFFF` | `#FFFFFF`, or the light green `#4ade80` |

`#16A34A` and `#166534` on a black field fail. The reference black headline uses a green that reads darker than the white words beside it. Those words are `#FFFFFF`. Green is allowed on black only as the light green `#4ade80`, and only for that one phrase.

On a pale page the accent is the dark green `#166534`. A light green on a pale page fails.

Green is not the accent on every section. Use it when the pair above holds. When it does not, use the body ink and skip the accent.

The file `51` chip `#ffda46` stays the chip on the dark canvas headline. It is not this phrase accent.

---

## 3. Call pair

The reference header joins two actions in one capsule: a light action, the word OR, and a solid action.

| Part | Rest | Hover |
| :--- | :--- | :--- |
| Light action | Fill `#FFFFFF`, ink `#181208`, one icon, one verb | Fill `#e8eef6`. Ink stays `#181208`. |
| OR disc | Fill `#0d0e12`, ink `#FFFFFF`, the word OR | No change. |
| Solid action | Fill `#16A34A`, ink `#FFFFFF`, one icon, one verb | Fill `#166534`. Ink stays `#FFFFFF`. |

The three parts share one control. Height `40px`. Outer radius is a pill. This pill is only this call pair. A form button stays at `12px` or less, and a toolbar stays at `2px`–`4px`. Hover does not translate, scale, or lift any part. The pair is the one ask on that page.

A page with a single ask uses one solid pill instead: fill `#16A34A`, ink `#FFFFFF`, hover fill `#166534`. It sits on the dark card. It does not grow a second button.

Awansoft's header is two separate buttons with a gap: an outline action and a solid action. Take the pair of actions from that header. Take the joined OR capsule from the reference screen. File `11` still describes the six button variants. This call pair does not use magnetic strength, `.shine-sweep`, the lift shadow, or `active:translate-y-[1px]`.

---

## 4. Awansoft slider

The slider is the testimonial rotator in Awansoft `src/components/home/testimonials.tsx`.

| Behavior | Value |
| :--- | :--- |
| Visible slide | One quote in the main pane |
| Advance | Every `7000ms` |
| Pause | Pointer hover, keyboard focus, and while the content builder is on |
| Counter | `01 of NN` |
| Jump list | One button per slide. The current row uses the muted surface. |
| Frame radius | `10px` |
| Change | Opacity over `300ms` |

Reduced motion changes opacity only. It does not move the slide on the y axis.

The Awansoft arrows use `translate-x` on hover. Do not copy that. Previous and Next change color only. `transform` stays `none`. Do not copy `--shadow-lift` onto the frame.

The logo rail beside it is a continuous slider, not a second quote rotator.

| Behavior | Value |
| :--- | :--- |
| Motion | `38s` linear, `translate3d` from `0` to `-50%` |
| Rows | Two. The second row runs in reverse. |
| Hover | `animation-play-state: paused` |
| Edges | Fade the first `8%` and the last `8%` |
| Reduced motion | A horizontal scroller of the real items. The doubled loop is hidden. |
| Tile radius | `12px`. The source tile uses `20px`. Do not copy `20px`. |

Do not copy a partner name, a quote, or a person name into the sample.

The active jump-list button marks `aria-current="true"` (boolean). Interactive slider and call-pair controls show an instant `:focus-visible` ring with zero transition delay. Under `@media (prefers-reduced-motion: reduce)`, `.partner-marquee-viewport` sets `overflow-x: auto` (horizontal scroller of the real items), hides the doubled marquee track, and removes the `8%` edge fade mask.

In the `gitmap` repository, this file and prompt `16` govern specification and prompt maintenance only — do not invent a product screen inside `gitmap`, and do not edit external repositories unless explicitly instructed.

File `19` still governs other carousels. This slider does not scale an image on hover. File `19` turns a general marquee into a grid under reduced motion. This logo rail keeps the measured fallback: a horizontal scroller of the real items.

---

## 5. Target Component Specifications for F2–F7 (Spec-Only)

> [!IMPORTANT]
> **Spec-Only Boundary**: No product UI code in `web-system/awansoft` or `wp-exam` is modified under this specification pass. All token contracts, layout counts, and hover bans below govern future implementation tasks only.

| Task ID | Rule Summary | Awansoft Spec Target (Deferred Code) | `wp-exam` Spec Target (Deferred Code) | Spec Invariant |
| :--- | :--- | :--- | :--- | :--- |
| `F2` | Dark `2x2` fact panel (`data-card-count="4"`, `data-card-layout="2x2"`) | `src/components/home/about-stats.tsx`, `src/components/home/what-we-do.tsx` | `src/components/public/layouts/version-6-telemetry-hub.tsx` | `#0d0e12` panel, `#ffffff` value, `12px` `#4ade80` kicker (max 4 words), `14px` `#cbd5e1` caption, `16px` radius, `1px` `#1e2432` cell divider, `data-hover-kind="none"`, `transform: none` |
| `F3` | Single highlighted phrase (2–3 words max per headline) | `src/components/home/hero.tsx`, `src/components/home/final-cta.tsx`, `src/components/primitives/surfaces.tsx` | `src/components/public/LandingPage.tsx`, `src/components/public/layouts/version-7-velocity-studio.tsx` | Pale field: `#13201B` body ink + `#166534` single phrase accent. Dark field: `#FFFFFF` body ink + `#FFFFFF` or `#4ade80` single phrase accent (`#16A34A`/`#166534` banned on black) |
| `F4` | Joined 3-part Call Pair capsule (`40px` height, pill outer radius) | `src/components/site/site-header.tsx`, `src/components/conversion/sections.tsx`, `src/components/primitives/awan-button.tsx` | `src/components/public/home-layout-switcher.tsx`, `src/components/public/LandingPage.tsx` | Light `#FFFFFF` (`#181208` ink, hover `#e8eef6`) + `#0d0e12` `OR` disc (`#FFFFFF` ink, static) + `#16A34A` solid (`#FFFFFF` ink, hover `#166534`); zero `transform`, zero `.shine-sweep`, zero magnetic `0.22` |
| `F5` | Single-quote rotator (`7000ms` auto-advance, pause on hover/focus/builder) | `src/components/home/testimonials.tsx` | `src/components/public/layouts/version-5-cinematic-showcase.tsx` | One visible quote, `01 of NN` counter, jump-list buttons (`aria-current="true"` active), muted active surface, `10px` frame radius, `300ms` opacity transition |
| `F6` | Still arrow controls & reduced-motion opacity fallback | `src/components/home/testimonials.tsx` | `src/components/public/layouts/version-5-cinematic-showcase.tsx` | Previous/Next arrows change color only (`translate-x` & `--shadow-lift` banned, `transform: none`); `@media (prefers-reduced-motion: reduce)` changes opacity only (no Y-axis shift) |
| `F7` | Dual-row logo rail (`38s` linear `0` -> `-50%`) | `src/components/home/partners-rail.tsx`, `src/components/home/trust-marquee.tsx` | `src/components/public/layouts/version-2-modern-saas.tsx` | Row 2 reversed, `animation-play-state: paused` on hover, `8%` edge fade masks, `12px` tile radius; reduced motion sets `.partner-marquee-viewport` `overflow-x: auto`, hides doubled track, drops fade mask |

### 5.1 Verification & Non-Negotiable Negative Constraints

1. **No Fifth Fact & No Row-of-Four**: `data-card-count="4"` paired with `data-card-layout="2x2"` rejects any 5th cell or `1x4` fact strip. File `55` retains its separate short-action row-of-four exception only.
2. **Focus Visibility**: Active jump-list controls, call-pair actions, and slider arrows display instant `:focus-visible` ring with `0ms` transition delay.
3. **Zero Reference Copy Leakage**: Partner names, personal names, quotes, or clinic/country claims from external visual references must never appear in mock or production components.

---

## 6. Cross-References

| Reference | Location |
| :--- | :--- |
| Counts, including the row-of-four exception this panel does not use | [55-small-card-groups.md](./55-small-card-groups.md) |
| Chip yellow, a different accent | [51-neuromarketing-highlight-and-mind-map.md](./51-neuromarketing-highlight-and-mind-map.md) |
| Anti-slop floor and named exceptions | [52-anti-slop-floor.md](./52-anti-slop-floor.md) |
| Step checklist (Part F) | [54-weak-ai-build-checklist.md](./54-weak-ai-build-checklist.md) |
| Still controls, pale-field ink | [56-input-hover-and-strict-avoid.md](./56-input-hover-and-strict-avoid.md) |
| Instruction | [../../01-prompts/10-ui-and-design/16-fact-panel-and-slider.md](../../01-prompts/10-ui-and-design/16-fact-panel-and-slider.md) |
| Other carousels | [19-modern-motion-and-sliding-interactions.md](./19-modern-motion-and-sliding-interactions.md) |
| Six button variants, not used by this pair | [11-button-system.md](./11-button-system.md) |
