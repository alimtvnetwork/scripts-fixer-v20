# Form Hover — Strictly Avoid

These checkpoints match `02-spec/07-design-system/56-input-hover-and-strict-avoid.md`. A pass is the first column. A fail is the second.

| Checkpoint | Pass | Fail |
| :--- | :--- | :--- |
| Button hover position | `transform: none` | `translate3d(0, -2px, 0)` |
| Job card hover position | `transform: none` | `translate3d(0, -4px, 0)` |
| Option card hover position | `transform: none` | `translate3d(6px, 0, 0)` |
| Badge | no scale | `scale(1.05)` |
| Light-surface shadow | blur at most `2px`, `rgba(19, 32, 27, 0.12)` | `0 10px 24px`, `0 10px 30px`, `0 18px 36px`, `0 24px 60px` |
| Pale green field | ink `#13201B` on `#F0FDF4` and `#DCFCE7` | white or pale text on those fills |
| Input | radius `12px` or `16px`, border hover `#16A34A`, one `3px` side `#166534` | pill radius, inset glow, hover translate |
| Solid button | `#16A34A` to `#166534`, ink `#FFFFFF` | light green fill with light ink |
| Awansoft | button radius ceiling `12px` only | `--shadow-lift`, `--shadow-glow` `0 0 60px`, magnetic `0.22`, `active:translate-y-[1px]` |

Hover and active do not change `transform`, `top`, `left`, or `margin` on a button, an input, a label, or a choice card.
