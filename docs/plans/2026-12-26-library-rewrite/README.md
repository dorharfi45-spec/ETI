# Library rewrite: handoff and log

**Goal (the owner's words, in short):** he meets this material for the first time and almost nothing is clear.
Every subject must open with the standard college equations, explain every letter right after them, go from simple to
special, and stay short. He has asked for the letters several times. He does not want to review every tab.

**Read first:** `docs/CONTENT-RULES.md`. **The model to copy:** panes mec11, mec12, mec14 (he saw pictures of them on
2026-12-26 and said they look way better).

## Status

| Part | State |
|---|---|
| mec11, mec12, mec14: 10 cards, English + Hebrew | done, letter check passes |
| Methods pp_bi_mecwork, pp_bi_mecenergy, pp_bi_mecpower | done (letters in the first step) |
| Everything else: 545 cards and tools, 189 methods | **not done** |

`python3 tools/check_letters.py` flags 489 of 555 cards and tools. Some of those do explain the letter, in wording the
check doesn't recognize. The check covers cards only, not methods, and not labels inside pictures.

## Do it in this order

1. The rest of Mechanics, 2. the other physics subjects, 3. Calculus (functions, limits, derivatives, integrals,
series), 4. Statistics, probability, combinatorics, random variables, 5. Base (trig, algebra, geometry, powers, precalc, vectors).
One subject at a time: rewrite, check, look at it in both languages, commit, add a line to the log below.

## What is in this folder

- `physics.md`, `calculus_algebra.md`, `statistics_and_writing.md`: for every tab, the recommended card order, the
  equation to lead with, and **mistakes found in the current cards**. They were made from web sources (mostly OpenStax and MIT) and
  from a text dump that cut long explanations. Treat them as advice: check a claimed mistake before changing the card.
- `drafts/01.txt` + `drafts/00_dict.txt`: letter definitions in both languages for the trig, algebra, geometry, powers,
  precalc and geometric-vector cards **as they were before reordering**. Never built or checked. Format: `@card id`, then `letter ~ English ~ Hebrew`,
  or `letter=key` from the dictionary.
- `drafts/example-mec11-12-14.py`: the script that wrote the finished tabs, as an example of using `tools/cards.py`.
  It has already run; don't run it again.

## Ask the owner / look on his PC

- Which physics book does the course use? Cards say "the book" and "in this course" (torque M, angular momentum J, variance
  divided by n, quartile rule, arcsec range…). **Course notation wins** over the usual one, with one line saying so.
- `.gitignore` mentions course PDFs in `Files/sources/`. If they are on this PC, use them for order and notation. Never commit them.

## Traps

- Card ids (`data-id`) never change and are never reused for another subject: methods, his notes and his practice records point to them.
  Ask him before deleting or merging cards he may have edited or practiced.
- `he.json` matches a card's Hebrew to its blocks **by position**. Adding a line in English without Hebrew shifts everything.
  Use `replace_pane` in `tools/cards.py`: it writes both. It replaces the whole pane and drops translated picture labels (`s`): carry them over by hand.
- A method's text is its own key in `he.json` ("text"). Use `edit_method`; it also raises `v`, without which devices keep the old text.
- Write a half as `1/(2) mv²`: `(1/2)mv²` is drawn with ugly brackets. Write `m g h` with spaces: `mgh` is drawn upright.
- Tab order and names in the sidebar are in `Files/detabase.html` (`data-target` buttons). Some cards mention others by number ("Derivatives › 7"): update them when tabs move.
- Known bug, older than this work: on a card's own page, "In this concept" shows that card as "(deleted card)".

## Log

- **2026-12-26** Rewrote mec11, mec12, mec14 and their three methods. Displacement `S` is now `d` there (mec4 still shows `S`).
  Added the "What each letter means" list (`ul.letters`; counted last in `biBlocks`, so cards he edited earlier keep their block numbers).
  Fixed a bug in `texDraw`: a formula listed twice was drawn twice and lost its indices.
  Added `docs/CONTENT-RULES.md`, `tools/cards.py`, `tools/check_letters.py`, `CLAUDE.md`.
  On the branch `claude/work-energy-rewrite`, not merged into `main`.
