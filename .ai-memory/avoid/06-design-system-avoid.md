# Design System — Strictly Avoid

The table lives in `02-spec/07-design-system/59-strictly-avoid.md`. If this file and that file disagree, that file wins. If that file and files `46` through `58` disagree, those files win.

| Checkpoint | Fail |
| :--- | :--- |
| Dark on dark | Dark ink on a dark field. `--background` is the dark canvas and is not a text color |
| Light on light | Light ink on a light field. `text-primary` on `bg-primary/10` in light mode fails |
| Peer cards | Five or more, or five columns |
| Fact panel | One row of four, or a fifth fact |
| Three cards | A generic icon grid. A decision trio needs `data-card-reason="decision-trio"` |
| Chip | White ink, or `#FFAE00` used as the chip. Chip is `#ffda46` with ink `#181208` |
| Black headline | `#16A34A` or `#166534` on the accent phrase |
| Pale field | Light text on `#F0FDF4`, `#DCFCE7`, or `#4ade80` as the phrase |
| Hover | `translate`, `scale`, two hover kinds, or `transition: all` |
| CSS3 | Animating `width`, `height`, `top`, or `left`. A delayed focus ring |
| Slider | Arrow `translate-x`, `--shadow-lift` on the frame, y-move under reduced motion |
| Call pair | Magnetic `0.22`, `.shine-sweep`, `active:translate-y-[1px]` |
| Quota colors | `#171025`, `#40285e`, or `#1af18d` outside the quota bar |
| Stripe and chip | Swapping `#facc15` and `#ffda46` |
| Names | A person, clinic, country claim, phone number, or quote copied from a reference screen |
| Specs | Deleting a sentence in files `02` through `58` |
| Skill packs | Installing Hallmark, Impeccable, ECC, Ponytail, or a security-audit pack |

Form hover stays in [05-form-hover-avoid.md](05-form-hover-avoid.md).
