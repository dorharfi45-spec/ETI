# Statistics, probability, combinatorics and random variables: order and equations; evidence on writing clear cards

Scope: panes dst*, prb*, cmb*, rv* read in full in current_cards.txt; some cards checked in /home/claude/eti/Files/content/eti.html (read only). Web pages were read through a fetch tool that returns summaries, so numbers below come from those summaries. "[GK]" = general knowledge, not checked in a source.

## What order and notation do standard books use, where does the library deviate, and are there errors?

### Takeaway
The probability and random-variable tabs already follow the standard order closely. Descriptive statistics is the weak part: 15 tabs, concept cards before any formula, minor measures (mode, error rate, mid-range) before the mean and standard deviation, and shortcut formulas shown before definitions.

### Cited Findings
**Order in books**
- OpenStax book order: sampling and data; descriptive statistics; probability; discrete RVs; continuous RVs; normal; CLT; ... ; regression and correlation is ch. 12. The preface also offers a version with ch. 12 straight after ch. 2, which is what this library does — [OpenStax preface](https://openstax.org/books/introductory-statistics-2e/pages/preface)
- OpenStax ch. 2 order: graphs; histograms; percentiles/quartiles/IQR; box plots; center; skewness; spread — [LibreTexts copy of OpenStax ch. 2](https://stats.libretexts.org/Bookshelves/Introductory_Statistics/Introductory_Statistics_2e_(OpenStax)/02%3A_Descriptive_Statistics)
- OpenStax (Business) spread section: deviation from the mean, variance as average squared deviation, standard deviation as its root, examples, frequency tables, then z-scores. The computational form is given as an alternative — [OpenStax 2.7](https://openstax.org/books/introductory-business-statistics-2e/pages/2-7-measures-of-the-spread-of-the-data)
- Ross: counting principle, permutations, combinations, multinomial; then sample space, axioms, simple propositions, equally likely outcomes; then conditional probability, Bayes, independence; then RVs: discrete RVs, expectation, E of a function, variance, binomial, Poisson, others; then continuous, uniform, normal; then joint, independence; then E of sums, covariance, correlation — [Pearson contents, Ross 10e](https://www.pearson.com/en-us/subject-catalog/p/first-course-in-probability-a/P200000006334/9780138027889)
- Blitzstein & Hwang: counting is in ch. 1 with sample spaces; ch. 2 conditional probability, Bayes and total probability, then independence; ch. 3 RVs, pmf, binomial, hypergeometric, uniform, then CDF; ch. 4 expectation, linearity, geometric, variance, Poisson; ch. 5 continuous; ch. 7 joint, covariance. Sets and sums are in the maths appendix — [Routledge contents](https://www.routledge.com/Introduction-to-Probability-Second-Edition/Blitzstein-Hwang/p/book/9781138369917)
- MIT 18.05 (2022): counting and sets; probability; conditional probability, independence, Bayes; discrete RVs; expected value; variance; continuous RVs; joint; covariance — [MIT OCW](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/pages/classes-reading-and-in-class-materials)

**Equations and notation**
- Spread: sample s = √(Σ(x − x̄)²/(n − 1)); population σ = √(Σ(x − μ)²/N) — [OpenStax 2.7](https://openstax.org/books/introductory-business-statistics-2e/pages/2-7-measures-of-the-spread-of-the-data). OpenStax is not uniform: its Introductory Statistics formula review gives a grouped s_x = √(Σfm²/n − x̄²), i.e. dividing by n — [ch. 2 review](https://openstax.org/books/introductory-statistics-2e/pages/2-formula-review)
- Percentile position in OpenStax: i = (k/100)(n + 1); grouped mean Σfm/Σf — [ch. 2 review](https://openstax.org/books/introductory-statistics-2e/pages/2-formula-review)
- Probability: P(A|B) = P(A AND B)/P(B); independence P(A AND B) = P(A)P(B); addition and multiplication rules — [ch. 3 review](https://openstax.org/books/introductory-statistics-2e/pages/3-formula-review)
- Discrete RVs: μ = Σ xP(x), σ = √(Σ(x − μ)²P(x)); X ~ B(n, p), G(p) (number of trials until first success), P(μ); q = 1 − p — [ch. 4 review](https://openstax.org/books/introductory-statistics-2e/pages/4-formula-review). The library's B, G, P, q and its geometric convention match.

**Current cards that need correcting** (own check of the card text)
- dst7 "What a measure of spread must do": says spread is 0 *exactly when* all values are equal. False for the IQR: 1, 5, 5, 5, 5, 5, 9 has Q1 = Q3 = 5, IQR 0. Say "0 when all the values are equal".
- dst8 "Pooled variance": the formula is right, but it is the **total variance of the combined groups** (within + between). "Pooled variance" normally means only the within-group part, Σ(n_j − 1)s_j²/Σ(n_j − 1) [GK]. Rename to "Variance of combined groups"; keep the course's Hebrew term if it has one.
- dst6 skew card: "Symmetric: mode, median and mean coincide" holds for one-peak shapes. A symmetric two-peak shape has its modes away from the mean. Add "with one peak".
- prb3: additivity is stated for two events, yet the next card uses endless discrete spaces, which need additivity for infinitely many disjoint events [GK]. Half a line is enough.
- rv7 covariance: only the shortcut E(XY) − E(X)E(Y) is shown as the formula. The definition cov(X, Y) = E[(X − μ_X)(Y − μ_Y)] is missing. V(X + Y) is hidden in the note.
- dst7 variance card shows shortcut first and definition third, then a second card repeats the shortcut.
- No numerical error found in the examples recomputed: quiz table 6.65 and 1.7275; list 7.2; adding 6, 20 or 9 to 2,4,6,8,10; the s√((n+1)/n) threshold; hypergeometric 3/8; elevator 0.41; hearts 0.013; Bayes 0.47; ρ = 0.71; triangle density.

**Conventions that differ from US books but look like the course book's** (cards say "in this course", "the book's rule"): variance divides by n; quartile place n/4 rounded; (n)_k; E(X), V(X); C_k for percentiles; density g(x); universal set W. Changing these could make the student wrong in their own exam. Recommendation: keep, and state the usual alternative once.

### Inferences
**Global order.** Put Combinatorics before "Uniform probability space" or link to it there: Ross and MIT count first. Sets → probability → conditional is already right. Independence versus Bayes order varies between books (OpenStax and MIT list independence before Bayes; Ross and Blitzstein after), so leave it.

**Recommended card plan** (lead equation in brackets; keep = no order change)

*Descriptive statistics*
1. dst1 Data and variables: population and sample → variables and values → stages of a study (last).
2. dst2 Scales: keep.
3. dst5 Summation: move up to here, before any Σ is used. (dst3 already uses Σf(x) = n.) [Σ x_i = x_1 + … + x_n], then rules.
4. dst3 Frequency tables: frequency [Σf(x) = n] → relative and cumulative [f/n, F] → classes [a = L₁ − L₀, m = (L₀ + L₁)/2] → "which table?" cut to two lines and merged into classes.
5. dst4 Charts: bar chart/histogram [d = f/a] → shapes.
6. dst12 Center, single values: **mean** [x̄ = Σx_i/n, then Σx f(x)/n] → **median** [middle value, then the two place formulas] → mode → mid-range (last; not among the center measures in the OpenStax chapter).
7. dst13 Center, classes: mean [Σm f/n] → median [interpolation] → modal class → mid-range.
8. dst6 Choosing a center (move AFTER 6 and 7): skew → change of units [ȳ = bx̄ + a] → "best single guess" (optional, last). Drop "which formula for which data"; one line at the top of tabs 6 and 7 does the job.
9. dst14 Spread, single values: range [max − min] → **variance and standard deviation** [s² = Σ(x_i − x̄)²/n, s = √s²; table form next; shortcut last in the same card] → quartiles and IQR → mean absolute deviation → error rate and largest error (last, one card). Delete the separate shortcut card; move its derivation under the variance card.
10. dst15 Spread, classes: variance [Σ(m − x̄)² f/n; then shortcut] → quartiles → MAD → range and error rate.
11. dst7 About spread: put "what spread means" as two opening lines of dst14; move change of units [s_y = |b| s_x] after dst15; drop "which formula".
12. dst9 Relative position: **z-score first** [z = (x − x̄)/s] with the 70/75 exam example inside it → percentiles → percentile rank. Merge "why relative position" into the z-score card.
13. dst8 Combining groups: combined mean → combined variance. Keep after spread.
14. dst10 Correlation: scatter → covariance [definition, then shortcut] → r [cov/(s_x s_y)] → properties. In the r card show one formula plus the z-score form; fold away the other two.
15. dst11 Changes in data: start with the **summary table**, then adding one → removing one → changing one value → adding two around the mean → table changes. Drop "adding or multiplying by a constant" and "combining groups, z and r": both repeat other cards (link instead).

The ungrouped/grouped split is kept because the pane ids (dst12–15) are later additions, which suggests it was made on purpose. If the student agrees, merging each pair into "list → table → classes" in one card per measure would remove about 8 cards.

*Probability*
- prb1 Sets: keep; in the laws card lead with De Morgan and complement, fold commutative and associative.
- prb2: keep. prb3: three properties → discrete spaces → relative frequency (or as a two-line intro).
- prb4: keep; complement alone first [P(Aᶜ) = 1 − P(A)], monotone and difference below; then addition.
- prb5: keep; [P(A) = N(A)/N(Ω)]. The current card uses N for the total and N(A) for a count, and prb3 uses N for repetitions: write N(Ω) for the total.
- prb6: definition → table → multiplication. Keep.
- prb7: lead with [P(A ∩ B) = P(A)P(B)], then the P(A|B) = P(A) reading; stages; "disjoint is not independent" last.
- prb8: lead with the two-part case [P(A) = P(A|B)P(B) + P(A|Bᶜ)P(Bᶜ)], then n parts. Bayes: lead with [P(B|A) = P(A|B)P(B)/P(A)], then the expanded sum.
- prb9: keep (tree → table); it is the worked method for prb8.

*Combinatorics*
- Merge to three tabs: (1) multiplication rule → n^k → n! as its own first formula → (n)_k = n!/(n − k)!; (2) C(n,k) = n!/(k!(n − k)!) → properties → repeated items (multinomial) → which-formula table (last, after everything it sums up; mark it "3 formulas, 2 questions"); (3) counting for probability: consistent counting first (it is the rule), all different, hypergeometric.
- The table marks "order doesn't matter, repeats allowed" as not in the course. Leave.

*Random variables*
- rv1 + rv2 merge: what an RV is → P(X = x) → F(x) = P(X ≤ x).
- rv4 expectation and rv5 variance move **before** rv3 distributions (Ross and OpenStax do this; Blitzstein introduces binomial, hypergeometric and uniform before expectation, so the current order is not wrong, only less convenient). Then each distribution card can hold its own E and V, and the summary table closes the tab.
- rv4: [E(X) = Σ x P(X = x)] → E(aX + b) → E(g(X)).
- rv5: [V(X) = E[(X − μ)²]] → σ → shortcut → V(aX + b).
- rv3: binomial first (with Bernoulli as n = 1) → geometric → Poisson → uniform → table. Uniform may also stay first as the easiest; either is fine.
- rv8 → rv9 (continuous, normal) may move before rv6–rv7 (joint, covariance), as in Ross and MIT. Optional; keep if the course book goes discrete first.
- rv7: E(X + Y) and E(XY) → covariance [definition, then shortcut] → V(X + Y) = V(X) + V(Y) + 2cov(X, Y) as its own formula → ρ → "uncorrelated is not independent" last.
- rv8: density → F → uniform. Keep. rv9: split the Φ card: standardize [Z = (X − μ)/σ] → read Φ → interval → symmetry.

### Gaps
- The student's course book was not seen, so its conventions and exam order are inferred from the cards' own remarks.
- Section order inside MIT 18.05 readings was not opened (PDF not returned).
- Book tables of contents show order, not each book's exact lead equation; "definition before shortcut" is sourced only from OpenStax.

## What does the evidence support about writing clear, concise explanations for a self-studying beginner?

### Takeaway
Best supported for beginners: give full worked solutions, cut extra material, keep text next to its picture or formula, and introduce terms first. Most effects come from short experiments, often lab lessons with narration, so apply the direction, not the exact size.

### Cited Findings
- **Worked examples, maths:** meta-analysis of 55 studies, 181 effects: g = 0.48. Correct examples alone did better than incorrect or mixed ones. Adding self-explanation prompts was linked to *smaller* gains — [Barbieri et al. 2023](https://link.springer.com/content/pdf/10.1007/s10648-023-09745-1.pdf)
- **Alternate examples and problems:** rated moderate evidence. The guide suggests a solved item for every other problem, fewer examples as skill grows, and notes that less explanation inside an example can work better — [IES guide 2007](https://ies.ed.gov/ncee/WWC/Docs/PracticeGuide/20072004.pdf)
- **Beginners need more guidance:** 60 studies: low-knowledge learners gained from high assistance (d = 0.505), high-knowledge learners from low assistance (d = −0.428) — [Tetzlaff et al. 2025](https://d-nb.info/1398457086/34)
- **Pre-training (terms first):** 10 of 10 tests, median d = 0.78; may not hold for simple material, knowledgeable learners or learner-paced lessons — [Mayer summary](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)
- **Coherence (cut extras):** 18 of 19 tests, d = 0.86. **Signaling:** 26 of 28, d = 0.70, best used sparingly. **Segmenting:** 7 of 7, d = 0.67. **Conversational wording:** 13 of 15, d = 1.00 — [same Mayer summary](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)
- **Segmenting, independent check:** 88 comparisons, only small-to-medium effects on retention and transfer — [Rey et al.](https://is.mpg.de/publications/rey2018segmenting)
- **Text beside the picture:** 58 comparisons, 2,426 learners, g = 0.63 — [Schroeder & Cenkci 2018 summary](https://www.clearinghouse.edu.tum.de/wp-content/uploads/2019/06/CHU_KR-23_Schroeder-2018_Lernmaterial.pdf)
- **Simple parts before the whole:** four experiments favoured learning separate elements first, for certain learners only — [Pollock, Chandler & Sweller 2002](https://ro.uow.edu.au/edupapers/145)
- **Concrete to abstract:** moderate evidence for linking the two; starting concrete and fading to abstract beat either alone in one study. **Quizzing:** strong evidence for re-exposure through quizzes — [IES guide](https://ies.ed.gov/ncee/WWC/Docs/PracticeGuide/20072004.pdf)
- **Counter-evidence:** trying a problem before instruction beat instruction first (g = 0.36, 53 studies), more so for older students and well-designed tasks — [Sinha & Kapur 2021](https://ouci.dntb.gov.ua/works/4KnMgZq7). This concerns designed exploration followed by teaching, so it does not argue against clear reference cards.

### Inferences
**Card template (in this order):** title → one line saying what the quantity is → standard formula, simplest case → symbol list with units → one or two lines of meaning → worked example → general case or shortcut → when it applies / common mistake.

| Rule | Strength |
|---|---|
| 1. Show a full worked example in every formula card, right after the formula; correct solutions only | Strong |
| 2. Cut anything that does not help use the formula | Strong direction; mostly lab lessons |
| 3. Put labels on or beside the figure; define symbols beside the formula, never in another tab | Strong for figures; symbols by extension |
| 4. Name each symbol in words before or directly under its first formula | Moderate; pre-training was tested on lessons, not cards |
| 5. Simple case first, general case in a later block or card | Moderate; thin direct evidence |
| 6. One idea per card, one lead formula, visually marked; at most one other emphasis | Moderate |
| 7. Definition before shortcut or derivation | Textbook practice, not an experimental finding |
| 8. Plain, direct wording ("you") | Moderate |
| 9. Then one practice problem or quiz item, outside the card | Moderate to strong |

- Suggested size (judgement, no study found): 60–120 words plus one example of 3–5 lines; extra derivations collapsed.
- The four same-meaning formulas for r and the five lines in the variance card break rules 2 and 6.

### Gaps
- No source found giving an ideal word count, or testing "symbols above" against "symbols below" the formula.
- Meta-analyses were read from abstracts or summaries. Sinha & Kapur's reported bias-corrected value (0.87) is larger than the raw one, which is unusual; not relied on.
