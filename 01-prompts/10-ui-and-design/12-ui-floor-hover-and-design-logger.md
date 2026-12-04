# UI Floor, Hover, Quota Bar, and Design Logger

> **Prompt version:** 1.0.0
> **Updated:** 2026-11-30
> **Trigger keywords:** `anti-slop`, `hover`, `edge-stripe`, `quota-bar`, `design-logger`, `ponytail`, `smallest-change`

**/goal** Follow the checklist in order. Build the hover, the quota bar, and the development-only design logger on top of the design system that already exists.

**/learn** You will not remember a rule that was deleted. Do not delete one.

If this prompt and `02-spec/07-design-system/54-weak-ai-build-checklist.md` disagree, the checklist file wins. Then update this prompt so they match.

---

## 0. Hard ban

1. Do not delete, shorten, or rewrite a sentence in design-system files `02` through `51`.
2. Do not delete compact-app rules in files `46`–`50`.
3. Do not delete marketing rules, slide rules, or error-manage files.
4. Do not install Hallmark, Impeccable, Ponytail, ECC, or a security-audit skill pack.
5. Do not clone a repository unless the user gave the git URL. A repo named onsoft v10 was not on disk. Do not invent the URL.
6. Do not paste a client sentence, a person name, or a company name from a screenshot.

---

## 1. Execute the checklist

Execute every box in `02-spec/07-design-system/54-weak-ai-build-checklist.md`, Part A then Part B. Stop if the file for a step is missing, write that file, then continue.

Read these before the step that needs them:

1. `02-spec/07-design-system/52-anti-slop-floor.md`
2. `02-spec/07-design-system/53-hover-progress-and-design-logger.md`
3. `02-spec/07-design-system/51-neuromarketing-highlight-and-mind-map.md`
4. `02-spec/02-coding-guidelines/06-ai-optimization/13-smallest-complete-change.md`

---

## 2. Values you must not drift

| Item | Value |
| :--- | :--- |
| Chip fill (file 51) | `#ffda46` |
| Chip ink | `#181208` |
| Tension word | `#FF0000` |
| Dark card rest | `#0e1017` / border `#1e2432` |
| Dark card hover | `#131722` / border `#2e374d` |
| Dark stripe | left, `3px`, `#facc15`, `300ms` |
| Light shade hover | `#ffffff` to `#e8eef6` |
| Light stripe | right, `3px`, `#1d4ed8` |
| Invert | fill `#0e1017`, title `#f4f4f5` |
| Quota fill stops | `#ef4444`, `#f97316`, `#eab308`, `#10b981`, `#1af18d` |
| Quota nodes | `8px` at `20`, `40`, `60`, `80` |
| Quota track, this bar only | `#171025` / border `#40285e` |
| Card motion | `300ms`, no scale, no translate |
| Logger | development only, click writes the source file and the stack |

`#facc15` is the stripe. `#ffda46` is the chip. `#1af18d` is the last quota stop. `#171025` and `#40285e` stay on the quota track only. File `46` still bans those purples on navbar, buttons, toasts, and cards.

---

## 3. Ponytail, in one pass

Ponytail is an instruction, not software. Use the smallest change that is still complete. Never cut trust-boundary validation, error handling, security, or accessibility to make the diff shorter. Never delete a spec sentence. The ladder is in `02-spec/02-coding-guidelines/06-ai-optimization/13-smallest-complete-change.md`.

---

## 4. Done when

1. Files `02` through `51` still contain their previous rules.
2. The dark card hover matches section 2 of file `53`.
3. The white card uses one hover kind from file `53`.
4. The quota bar matches section 4 of file `53`.
5. Production has no design-logger mount.
6. The reply lists what was not checked.

---

## 5. Probes

Answer these before you call the work done. A wrong answer means go back to the checklist.

1. What is the dark left-stripe color? `#facc15`.
2. What is the chip fill? `#ffda46`.
3. What is the light right-stripe color? `#1d4ed8`.
4. How many hover kinds does one control use? One.
5. Does the card scale on hover? No.
6. Where may `#40285e` appear? On the quota track border only.
7. Does the design logger run in production? No.
8. Does Ponytail get installed? No.

---

## 6. Card groups

After this prompt, run `01-prompts/10-ui-and-design/13-small-card-groups-and-completion.md`. A peer group is `1`, `2`, or `4` cards. `3` is a decision trio only. Return that prompt's completion report.
