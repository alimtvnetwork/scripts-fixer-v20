# Contrast, Color Split, Spacing Scale, Borders & Proximity Binding (`Plan 572`, `W01`–`W02`)

> **Additive Tier-2 Card (`<= 180` lines):** Companion to [`00-universal-ai-contract.md`](00-universal-ai-contract.md). Legacy `02-*` through `58-*` remain intact.

---

## 1. Robin Williams Contrast Law (Kill "Near-Miss" Errors)

> *"If two elements are not the same, make them very different. Under ~10% difference reads as a mistake."*

| Property | Binary Rule |
| :--- | :--- |
| **Heading-to-Body Ratio** | Heading MUST be **`>= 1.5×`** its body text (`24px` over `16px`; `20px` over `13px`). Never `18px` over `16px`. |
| **Neutral Gray Separation** | Adjacent gray surfaces/inks MUST be **identical** or separated by **`>= 15` lightness points** (`#080A0F` canvas vs `#131722` elevated; `#F4F6FA` ink vs `#A1A8B8` muted). |
| **Gap Ratio** | Two gaps on one screen MUST be **equal** or **at least `2×` apart** (`8px` and `16px`, or `16px` and `32px`; never `12px` beside `14px`). |

---

## 2. 60 / 30 / 10 Color Split, 4% Neutral Tint & Blur Test

- **60% Neutral Canvas:** `--ds-bg` (`#080A0F` dark / `#F4F8F5` light).
- **30% Secondary Structure:** Sidebars, lanes, cards (`--ds-subpanel` / `--ds-surface`).
- **10% Accent (`--ds-brand`):** Primary CTA and active selection only (`#22C55E` dark / `#15803D` light — **not** forced Indigo).
- **Max `3` Accent Elements Per Screen:** Placing `--ds-brand` on `> 3` elements in one viewport kills hierarchy.
- **4% Neutral Hue Tinting:** Mix `~4%` of the brand hue into neutral surfaces so modes feel cohesive rather than raw `#000`/`#808080`.
- **Blur Test (Visual QA):** Apply `filter: blur(8px)` to the screenshot. You MUST see **3 calm flat zones (`60 / 30 / 10`)**, never confetti (rainbow icon boxes + neon badges + multi-color bars).

### Optional Editorial 2-Color + 1 Spark Palettes (Marketing/Slides Only)

| Palette | Base Pair | Tiny Spark Accent |
| :--- | :--- | :--- |
| **Stride Editorial** | Clay Red `#C15334` + Bone White `#F2E8DC` | Acid Green spark |
| **Vault Fintech** | Midnight Navy `#060D20` + Ice Blue `#DCEBFF` | Hot Coral spark |
| **Sundae Playful** | Bubblegum Pink `#FB86B6` + Cherry Red `#B0122B` | Lemon Yellow `#FFF04D` (`1` tiny badge/CTA only) |

---

## 3. Strict 8px Spacing Scale (Zero Random Gaps)

- **Allowed Scale:** **`4, 8, 16, 24, 32, 48` px** (`12px` permitted only for compact desktop toolbars per Spec `569`). Never `13px`, `15px`, or `19px`.
- **3-Gap Rule Per Screen:** Use **3 tiers** on most screens: Tight (`8px`), Default (`16px`), Section (`32px`).
- **Padding Follows Type:** `16px` labels receive `8–12px` padding; `48px` titles receive `>= 32px` breathing room.
- **Inside < Between:** Space inside a group MUST be strictly smaller than space between groups (`8px` label-to-field, `32px` between sections).

---

## 4. Border Elimination Law

1. **Gap First:** Replace lines between sibling groups with **`24px` whitespace**.
2. **Surface Shift Second:** Group rows via `--ds-surface` over `--ds-bg` instead of nested boxes.
3. **One Divider Per Level Max:** Never combine an outer card border with full-width bottom borders on every child row.
4. **Low-Opacity Dividers:** Cap structural dividers at **`6%–8%` white** (`rgba(255,255,255,0.08)`).
5. **Inset List Dividers:** Start row dividers at the **text column**, never under the leading icon column.
6. **Data Tables:** Keep subtle horizontal row lines; **drop vertical column lines** (`tabular-nums`, right-aligned numbers).
7. **Save Borders For State:** Reserve crisp borders for focus/selection signals.
8. **MANDATORY INPUT EXCEPTION:** Form inputs MUST retain a visible outline at **`>= 3:1` contrast** (never `8%` white) so inputs remain unmistakably editable.

---

## 5. Proximity Binding Laws

- **Field Label Binding:** Label sits **`8px`** above its own input and **`>= 24px`** below the previous field.
- **Section Heading Air:** Section heading needs **`>= 2×` space ABOVE as BELOW** (`32px` top / `12–16px` bottom).
- **Wide-Row Pair Cap:** Keep label-to-value horizontal span **`<= 600px`** on wide settings rows.
- **Primary Button Binding:** Place submit buttons **`16–24px`** directly below the last field.
- **Caption Binding:** Image captions sit **`<= 0.5×`** as far from the image as from the next paragraph.

---

## 6. Binary `DO` / `DO NOT`

| DO | DO NOT |
| :--- | :--- |
| Use `24px` over `16px` (`>= 1.5×`) headings and `4/8/16/24/32/48` scale. | Use `18px` over `16px`, `12px` beside `14px`, or `13px`/`15px` gaps. |
| Keep `<= 3` `--ds-brand` spots per viewport; pass the Blur Test. | Give every row a different rainbow icon badge. |
| Use `24px` gap + surface value shift before adding borders. | Stack outer borders + inner row dividers + vertical table gridlines. |
| Keep `<input>` outlines at `>= 3:1` contrast. | Render borderless `8%` opacity text inputs. |
| Place `>= 2×` space above section headings vs below. | Center headings `16px` top / `16px` bottom. |
