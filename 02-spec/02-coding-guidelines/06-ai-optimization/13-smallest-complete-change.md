# Smallest Complete Change

> **/goal** Make the smallest change that still works, and keep every trust-boundary check.
> **/learn** This is an instruction. Do not install a plugin to follow it.

**Version:** 1.0.0
**Updated:** 2026-11-30

---

## 1. What this is

Ponytail is one page of advice. It is not a product, a dependency, or a skill pack. Do not install it. Do not vendor it into this repository.

The advice is: a senior engineer writes the smallest change that is still complete. Short is not the goal. Complete and small is the goal.

---

## 2. Ladder — stop at the first step that works

Ask these in order. Stop at the first yes.

1. Does this need to exist? If the behavior is already there, do not add a second copy.
2. Is the behavior already in this repository? Call that code.
3. Can the language standard library do it? Use the standard library.
4. Is a dependency already installed that does it? Use that dependency. Do not add a new one for one call.
5. Can the change be one line? Write that line.
6. Otherwise write the minimum complete change. No extra helper, no extra file, no extra abstraction.

---

## 3. Never delete these to look brief

- Validation on a trust boundary (user input, network, file path, command argument).
- Error handling. Log the operation and the key inputs, then return or throw the typed error.
- Security checks.
- Accessibility (name, focus, contrast, reduced motion).

"Deletion beats addition" applies to unused code. It does not apply to spec sentences. Do not delete a rule in `02-spec/` because a shorter file would be easier to read. A weaker agent will not remember a deleted rule.

---

## 4. Review

1. Read the code the change touches, not only the diff.
2. Rank findings. A broken trust boundary outranks a naming nit.
3. End the review with what you did not check.
4. A verdict is one of `confirmed`, `needs_validation`, or `rejected`.
5. Do not confirm your own finding. If nobody else has checked it, the verdict is `needs_validation`.
6. Do not copy attack steps, hunting prompts, or exploit procedures into a review note.

---

## 5. Feedback loop

A bug is done when a tight check fails before the fix and passes after it. Use one of: a failing test, a `curl` of the endpoint, a CLI fixture, a headless browser step, or a replay. Redact secrets before you paste a log. Ask once where the issues and the docs live, then use that answer.

---

## Cross-References

| Reference | Location |
| :--- | :--- |
| Anti-hallucination rules | [02-anti-hallucination-rules.md](./02-anti-hallucination-rules.md) |
| UI floor, hover, progress, design logger | [../../07-design-system/54-weak-ai-build-checklist.md](../../07-design-system/54-weak-ai-build-checklist.md) |
