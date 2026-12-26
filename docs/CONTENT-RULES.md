# How library cards are written

The owner's rules. They apply to every card and method, new or changed, in English and in Hebrew.

1. **Standard equation first.** The first thing in a card is the equation as college courses teach it, in its
   simplest form. No unusual notation, no general form, no derivation before it.
2. **Then every letter.** Right under the equations: the "What each letter means" list (`ul.letters`), one line per
   letter, sign and index: what it is in plain words, and its unit. A letter that appears only in the explanation is
   said there, the first time ("where `a` is the acceleration"). A letter is never assumed from another card.
3. **Then the explanation:** what it says in plain words, one worked example with numbers, and where it comes from.
4. **Simple before special.** A tab opens with a card of its main equations together. Special cases, angles,
   integrals, vector forms and formal definitions come in later cards or at the end of a card.
5. **One letter, one meaning** inside a card; the same letter for the same thing across a subject.
6. **Short.** Leave out what a student doesn't need to use the equation. Short sentences.

A method's letters go at the end of its first step, under `### What each letter means`.

Write cards with `tools/cards.py` (it makes both languages and stops when the math differs). Card ids never change:
methods, notes and practice records point to them. Raise a method's `v` when its text changes (`edit_method` does).

Check: `python3 tools/check_letters.py mec11 mec12` fails if a letter in those tabs is not explained;
with no names it reports the whole library. Subjects that are finished: Mechanics, Thermodynamics (mec13, mod2), Waves, Optics, Electricity and magnetism, Modern physics, Functions, Limits, Derivatives, Integrals, Series, Statistics, Probability, Combinatorics, Random variables, Trigonometry, Algebra, Geometry, Powers and logarithms, Precalculus, Vectors, with their methods (`--methods mec wav opt elm mod fn lm dv in se dst prb cmb rv pcdom al tr ge pw lg la`).
