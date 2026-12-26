# Hover, Quota Progress, and Design Logger

> **/goal** Give every UI one approved hover, the approved quota bar, and a development-only click record.
> **/learn** Numbers below are the approved ones. Do not invent a second set for Flutter, Rust, or HTML.

This file is additive. Files `02` through `52` stay. Compact chrome still follows files `46`–`50`. The highlight chip in file `51` is a different yellow from the hover stripe.

---

## 1. One hover kind

Closed set: `none`, `shade`, `edge-stripe`, `invert`.

Write it on the element: `data-hover-kind="shade"`.

| Kind | When |
| :--- | :--- |
| `none` | Body text, and any control that should not react. This is the "not every time" case. |
| `shade` | Default for a white choice card and for a quiet button. |
| `edge-stripe` | Default for a dark instance card. Use it on a light card only when that card is the one that should feel 3D. |
| `invert` | One decision card on a light page. Fill goes dark, ink goes light. |

A control has one kind. Do not stack stripe, shade, and invert. Do not scale the control. Do not translate it. `transform` stays `none`.

Duration for color, border, opacity, and shadow: `300ms`. Dark stripe easing: `cubic-bezier(0.22, 1, 0.36, 1)`. Shade easing: `cubic-bezier(0.4, 0, 0.2, 1)`. Reduced motion: final frame, no transition.

The same hex values and the same duration apply in HTML, Flutter, and Rust. Do not add a Material splash or a second palette.

---

## 2. Dark instance card — approved

This is the Anti-Gravity Manager instance card the user approved.

Rest:

- Fill `#0e1017`. Border `1px solid #1e2432`. Radius `4px`. Ink `#ffffff`.
- Left stripe opacity `0`.
- Rows inside: title, account, model quota, weekly quota, projects, one checkbox row.

Hover and `:focus-within`:

- Fill `#131722`. Border `#2e374d`.
- Left stripe opacity `1`.
- Stripe geometry: `width: 3px`, `left: 1px`, `top: 4px`, `bottom: 4px`, `border-radius: 9999px`, color `#facc15`.
- Shadow: `inset 0 0 0 1px` at white `0.04`, plus `0 0 0 1px` slate at `0.16`, plus `0 2px 8px -2px` slate at `0.32`.
- A sky wash may sit on the card at no more than `6%` (`rgb(56 189 248 / 0.06)`). Do not increase it. Do not turn it into a blue fill. This is the "little bit of blue", and it is optional on top of the stripe.
- Amber or yellow surfaces keep ink `#090611`.

`#facc15` is the stripe. `#ffda46` is the file `51` chip. Do not swap them.

```css
.ds-hover-shade {
  transform: none;
  transition:
    background-color 300ms cubic-bezier(0.4, 0, 0.2, 1),
    border-color 300ms cubic-bezier(0.4, 0, 0.2, 1),
    box-shadow 300ms cubic-bezier(0.4, 0, 0.2, 1),
    color 300ms cubic-bezier(0.4, 0, 0.2, 1);
}

.ds-edge-stripe[data-field="dark"]::after {
  content: "";
  position: absolute;
  left: 1px;
  top: 4px;
  bottom: 4px;
  width: 3px;
  border-radius: 9999px;
  background: #facc15;
  opacity: 0;
  pointer-events: none;
  transition: opacity 300ms cubic-bezier(0.22, 1, 0.36, 1);
}

.ds-edge-stripe[data-field="dark"]:hover::after,
.ds-edge-stripe[data-field="dark"]:focus-within::after {
  opacity: 1;
}
```

---

## 3. Light choice card

Rest, from the approved white-card page. Copy the structure. Do not copy the question sentence.

- Page field is soft slate-blue `#EFF6FF` (locked per owner decision; matches `#e8eef6` hover shade and `#1d4ed8` right stripe). Card fill `#ffffff`. Title ink `#181208`. Support line `#475569`.
- Three cards in a row. Each card is a title plus one support line.
- Radius `16px` on this choice card only. Toolbars stay `2px`–`4px`.
- A quiet Skip control sits apart: transparent fill, `1px solid #cbd5e1`, ink `#181208`, radius `9999px`, hover kind `shade`.

Hover kinds on a white card:

| Kind | Result |
| :--- | :--- |
| `shade` | Fill `#ffffff` becomes `#e8eef6`. Ink stays `#181208`. Border `#e2e8f0` becomes `#cbd5e1`. |
| `edge-stripe` | Same `3px` pill as the dark card, on the right: `right: 1px`, `left: auto`, color `#1d4ed8`. Not wider than `3px`. Not a gradient. Not purple. |
| `invert` | Fill `#0e1017`. Title `#f4f4f5`. Support `#cbd5e1`. Border `#2e374d`. |

`#1d4ed8` is blue-700. It is the light-field stripe. It is not a purple-blue gradient.

---

## 4. Quota progress bar — approved

Source of the numbers: the running quota bar, not an older note that asked for `20px` nodes. The approved bar uses an `8px` node inside a `10px` track.

Layout, left to right: label, track, clock plus remaining time, percent.

| Token | Value | Scope |
| :--- | :--- | :--- |
| Track height | `10px` (`6px` compact) | This bar |
| Track min width | `126px` (`70px` compact) | This bar |
| Light track | `#e2e8f0`, border `#cbd5e1` | This bar |
| Dark track | `#171025`, border `#40285e` | This bar only. Still banned on navbar, buttons, toasts, and cards. |
| Fill | `#ef4444` `0–20%`, `#f97316` `20–40%`, `#eab308` `40–60%`, `#10b981` `60–80%`, `#1af18d` `80–100%` | This bar. `#1af18d` is not the chip fill. |
| Nodes | `20`, `40`, `60`, `80` only. No node at `0` or `100`. Size `8px` (`6px` compact). | This bar |
| Filled node color | `<=20 #ef4444`, `<=40 #f97316`, `<=60 #eab308`, else `#10b981` | This bar |
| Node shadow | `0 0 6px` at the node color, alpha `0.45` (`0.40` on the green node) | These nodes only. Buttons still follow file `47`. |
| Unfilled node | white at `15%` on dark | This bar |
| Row opacity | `0.85` rest, `1` on hover, `200ms` | This bar only |
| Fill clip | `240ms cubic-bezier(0.22, 1, 0.36, 1)` | This bar |
| Snap | under `1.5%` snaps to `0`, over `98.5%` snaps to `100` | This bar |
| Hover glow | `0 0 4px rgba(16, 185, 129, 0.15)`, opacity `0` until hover | This bar |

The unfilled part is the track. It is not a second gradient. The muted remainder on the weekly bar is this track.

```css
.ds-quota-fill {
  height: 10px;
  background: linear-gradient(
    90deg,
    #ef4444 0%, #ef4444 20%,
    #f97316 20%, #f97316 40%,
    #eab308 40%, #eab308 60%,
    #10b981 60%, #10b981 80%,
    #1af18d 80%, #1af18d 100%
  );
  clip-path: inset(0 var(--ds-quota-unfilled) 0 0 round 9999px);
}
```

---

## 5. Design logger — development only

A separate repo named onsoft v10 was not on disk. Do not invent a URL and do not clone one. The builder to copy is the Avansoft theme studio in Anti-Gravity Manager: `src/pages/ThemeBuilder/ThemeBuilderPage.tsx` and `src/pages/ThemeBuilder/AvansoftCanvas.tsx`.

Copy the record. Do not copy that studio's default primary `#7c3aed`. That purple is not an approved color.

`isDesignLoggerEnabled` is true only in a development build. In production the logger is not mounted, has no click listener, and leaves no `data-design-logger` attribute.

Hover may highlight. Only a click writes a record.

One change goes through one function. That function stores the previous value, applies the next value, and appends a step. Undo restores the snapshot. Do not mutate the live color and forget the previous value.

Record fields:

| Field | Meaning |
| :--- | :--- |
| `ComponentName` | What the user clicked |
| `DomTag` | The element |
| `CssVar` | The token, such as `--ui-surface-1` |
| `SourceFile` | Repo-relative path |
| `ScreenContext` | Which screen |
| `PointerKind` | `click` |
| `TokenKey` | Which token changed |
| `PreviousValue` | Hex or token before |
| `NextValue` | Hex or token after |
| `StepNumber` | Position in the stack |
| `ChangeStack` | The ordered steps |

Markdown the agent copies:

```text
Design change
- SourceFile: src/pages/instances/InstanceCard.tsx
- Clicked: Instance card surface
- PointerKind: click
- CssVar: --ui-surface-1
- From: #0e1017
- To: #131722
- Step: 1
```

This logger sits beside the website content builder in file `36`. The live content record is file `57`. This logger does not replace that builder.

---

## 6. Cross-References

| Reference | Location |
| :--- | :--- |
| Anti-slop floor and exceptions | [52-anti-slop-floor.md](./52-anti-slop-floor.md) |
| Highlight chip, a different yellow | [51-neuromarketing-highlight-and-mind-map.md](./51-neuromarketing-highlight-and-mind-map.md) |
| Purple ban that still holds outside this bar | [46-contrast-play-notification-and-instance-bars.md](./46-contrast-play-notification-and-instance-bars.md) |
| Glow cap that still holds on buttons | [47-css3-03s-motion-waterdrop-and-glow-restraint.md](./47-css3-03s-motion-waterdrop-and-glow-restraint.md) |
| Checklist | [54-weak-ai-build-checklist.md](./54-weak-ai-build-checklist.md) |
| Content builder record | [57-builder-record.md](./57-builder-record.md) |
