# Library rewrite: handoff and log

**Goal (the owner's words, in short):** he meets this material for the first time and almost nothing is clear.
Every subject must open with the standard college equations, explain every letter right after them, go from simple to
special, and stay short. He has asked for the letters several times. He does not want to review every tab.

**Read first:** `docs/CONTENT-RULES.md`. **The model to copy:** panes mec11, mec12, mec14 (he saw pictures of them on
2026-12-26 and said they look way better).

## Status

| Part | State |
|---|---|
| Mechanics, all 19 tabs (mec1–12, mec14–20): 71 cards, English + Hebrew | done, letter check passes |
| Mechanics methods (`pp_bi_mec…`): 30 | done, letters in the first step, `--methods mec` passes |
| Thermodynamics (mec13, mod2: 8 cards) and Waves (wav1–6: 21 cards), with their methods | done, letter check passes |
| Optics (opt1–5: 17 cards), with its methods | done, letter check passes |
| Electricity and magnetism (elm1–15: 49 cards), with its methods | done, letter check passes |
| Modern physics (mod1, mod3–10: 25 cards), with its methods. **All of physics now passes** (164 cards, 62 methods) | done, letter check passes |
| Functions, limits, derivatives (`fn`, `lm`, `dv`) | done (B328) |
| Integrals and series (`in`: 41 cards, `se`: 32 cards), with their methods. **All of calculus now passes** | done, letter check passes (B329) |
| Statistics, probability, combinatorics, random variables (`dst` 55 cards, `prb` 22, `cmb` 10, `rv` 24), with their methods | done, letter check passes (B330) |
| Base: trigonometry (`s1`–`s6`, 25 cards), algebra (`a1`–`a3`, 11), with their methods (`al`, `tr`) | done, letter check passes (B331) |
| Base: geometry (`g1`–`g8`, 28 cards), powers and logarithms (`p1`, `p2`, 12), with their methods (`ge`, `pw`, `lg`) | done, letter check passes (B332) |
| Base: precalculus (`c1`–`c5`, 13 cards), vectors (`la1`, `la2`, 11), with their methods (`la`) | done, letter check passes (B333) |
| Whole library: `check_letters.py` and `check_letters.py --methods` with nothing after them | 0 of 556 cards and 0 of 192 methods flagged (B333) |

`tools/check_letters.py` checks cards, `--methods mec` checks methods. Before the rewrite it flagged 489 of 555 cards. Some of those do explain
the letter, in wording the check doesn't recognize. It doesn't see labels inside pictures.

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

## How a subject is written (since 2026-12-26)

One text file per group of tabs in `tabs/` (format: the comment above `_old` in `tools/cards.py`), letters used again and again in
`tabs/letters.txt`. Build: `python -c "import sys; sys.path.insert(0,'tools'); import cards; cards.build('<file>', '<tabs/letters.txt>')"` (needs lxml, `PYTHONUTF8=1`).
All letters of a card end up in one list, wherever the `* ` lines stand. `k` lines and pictures are read from the **current** eti.html:
to build a file that uses `k` a second time, first put the old content back. A changed card order is noted in `#biLinks` `"was"`,
so devices follow it (`followCardOrder`). Table cells take formulas as `$...$`; plain text like `(1/2)MR²` comes out backwards in Hebrew.

**The course book** is Kirsh, יסודות הפיסיקה (his PDFs in `Files/sources/`). Its chapter order is the tab order. Its letters are kept: torque `M`,
angular momentum `J`, efficiency `E`, mechanical advantage `R`; a line in the card says what other books write.
One difference: distance is `d` in mec11 (approved), the book prints `S`.

## Traps

- Card ids (`data-id`) never change and are never reused for another subject: methods, his notes and his practice records point to them.
  Ask him before deleting or merging cards he may have edited or practiced.
- `he.json` matches a card's Hebrew to its blocks **by position**. Adding a line in English without Hebrew shifts everything.
  Use `replace_pane` in `tools/cards.py`: it writes both. It replaces the whole pane and drops translated picture labels (`s`): carry them over by hand.
- A method's text is its own key in `he.json` ("text"). Use `edit_method`; it also raises `v`, without which devices keep the old text.
- Write a half as `1/(2) mv²`: `(1/2)mv²` is drawn with ugly brackets. Write `m g h` with spaces: `mgh` is drawn upright.
- Tab order and names in the sidebar are in `Files/detabase.html` (`data-target` buttons). Some cards mention others by number ("Derivatives › 7"): update them when tabs move.
- `tools` keeps a card's sliders and solvers exactly as they are; `whole` keeps a card that is one big tool. Before `geometry.txt` and `algebra.txt` are built, `geo_fix.py` and `base_table.py` must run once.
- In Hebrew, an arrow between two formulas in text is written `←`. Always give the Hebrew version of such a line.
- Known bug, older than this work: on a card's own page, "In this concept" shows that card as "(deleted card)".

## Log

- **2026-12-26** Rewrote mec11, mec12, mec14 and their three methods. Displacement `S` is now `d` there (mec4 still shows `S`).
  Added the "What each letter means" list (`ul.letters`; counted last in `biBlocks`, so cards he edited earlier keep their block numbers).
  Fixed a bug in `texDraw`: a formula listed twice was drawn twice and lost its indices.
  Added `docs/CONTENT-RULES.md`, `tools/cards.py`, `tools/check_letters.py`, `CLAUDE.md`.
  On the branch `claude/work-energy-rewrite`, not merged into `main`.
- **2026-12-26 (B322, B323)** Published the work and energy tabs. Rewrote the rest of Mechanics: mec1–10, mec15–20, and the letters of all its methods.
  Added impulse, `M = Iα`, range and flight time. "Torque as a vector" is now "Torque and turning". Checked on screen in English and Hebrew, 820 and 375 px, light and dark.
- **2026-12-26 (B324)** Rewrote Thermodynamics and Waves. New: heat flow `H = kA(T₂ − T₁)/L` and thermal expansion (both from the book), `sin(kx − ωt)`. Fixed `v̄²` (it is the mean of the squares: now `v_(rms)²`).
- **2026-12-26 (B325)** Rewrote Optics (opt1–5) with the book's `s`, `p`, `m`. Added Malus and the resolution angle; the thin-film card now says when bright and dark change places; flat mirror: it swaps front and back, not left and right.
- **2026-12-26 (B326)** Rewrote Electricity and magnetism (elm1–15) and its 14 methods. Coil torque is now `M = NIAB sin α` as in the course book (it used `N` for two things). Voltage card starts from `ΔU = qΔV`. Added reactances. AC power: said that `P = IV` with rms values is only for a resistor. The builder accepts method steps that are only a formula.
- **2026-12-26 (B327)** Rewrote Modern physics (mod1, mod3–10). Fixed the size of the nucleus (it said a hundred-thousandth of the atom next to numbers that give 1/10,000). Added Rydberg's formula and the mass-defect formula. All of physics passes the letter check.
- **2026-12-26 (B328)** Rewrote Functions (fn1–8), Limits (lm1–8) and Derivatives (dv1–13) and their 41 methods. Added the squeeze theorem, `(arcsin x)'`, and `sec²x` as another name for `1/cos²x`. A critical point must be inside the domain. `tools/cards.py` now keeps plain tables with their Hebrew cells. Checked on screen in Hebrew (820 px) and English (375 px).
- **2026-12-26 (B329)** Rewrote Integrals (in1–18) and Series (se1–9) and their 31 methods. Substitution now uses the course book's `u` (it was `t`). Pressure is `P = ρgh` with the density in kg/m³. Added the average height of a graph and `∫ ln x dx`. Wide tables now scroll inside their card on a phone. All of calculus passes the letter check.
- **2026-12-26 (B330)** Rewrote Descriptive statistics (dst1–15), Probability (prb1–9), Combinatorics (cmb1–5) and Random variables (rv1–9) with their 29 methods, in the course book's order and letters. The mean, the median and the standard deviation now come first in their tabs. Found and fixed an app bug since B158: a comment in the middle of a line had switched off the drawing of "n choose k" and of hats and tildes. `tools/cards.py` now keeps a card in the tab it is in when its id names another tab.
- **2026-12-26 (B331)** Rewrote the base tabs Trigonometry (s1–s6) and Algebra (a1–a3) with their 9 methods. Fixed: `|E| ≤ 0` and `√f ≤ 0` do have a solution; the quadratic formula and the one-root case were missing; the radius is extended backwards for tan in QII and QIII. In Hebrew, solver rows, answers and the two angle tables now read left to right; tool titles no longer turn small letters into capitals. `tools/cards.py` keeps sliders and solvers as they are.
- **2026-12-26 (B332)** Rewrote the base tabs Geometry (g1–g8) and Powers and logarithms (p1, p2) with their 12 methods. Fixed: the opened circle equation is a circle only if D² + E² − 4F > 0; m₁m₂ = −1 doesn't fit vertical lines; a⁰ needs a ≠ 0 and even roots need a ≥ 0. Brackets inside a power, a^(f(x)), and a root with a small number, ⁿ√a, are now drawn properly (compared all 3,566 formulas before and after: 11 changed, all for the better).
- **2026-12-26 (B333)** Rewrote the base tabs Precalculus (c1–c5) and Vectors (la1, la2) with their 8 methods. Fixed: a critical point must be in the domain (1/x² at 0 isn't one); substitution uses u, like the Integrals tab; projection added to the dot product card. Letters with an arrow, hat or bar keep the space around + and =. The check over the whole library: 0 of 556 cards, 0 of 192 methods.
