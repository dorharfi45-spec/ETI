# Precalculus, functions, calculus, series, vectors: standard order and lead equations

Tags: [GK] = general knowledge, not source-checked. [J] = my judgment. Card ids are as in current_outline.txt. "Methods" = current_methods.txt.
Source keys (full URLs):
- OSC1 = OpenStax Calculus 1 key concepts: ch2 https://openstax.org/books/calculus-volume-1/pages/2-key-concepts ; ch3 https://openstax.org/books/calculus-volume-1/pages/3-key-concepts ; ch4 https://openstax.org/books/calculus-volume-1/pages/4-key-concepts ; ch5 equations https://openstax.org/books/calculus-volume-1/pages/5-key-equations ; sec 2.3 https://openstax.org/books/calculus-volume-1/pages/2-3-the-limit-laws
- OSC2 = OpenStax Calculus 2: ch2 equations https://openstax.org/books/calculus-volume-2/pages/2-key-equations ; ch3 https://openstax.org/books/calculus-volume-2/pages/3-key-concepts ; ch5 https://openstax.org/books/calculus-volume-2/pages/5-key-concepts ; ch6 https://openstax.org/books/calculus-volume-2/pages/6-key-concepts
- OSC3 = OpenStax Calculus 3 ch2 equations https://openstax.org/books/calculus-volume-3/pages/2-key-equations
- OSP = OpenStax Precalculus 2e: chapters https://math.libretexts.org/Bookshelves/Precalculus/Precalculus_2e_(OpenStax) ; ch5 https://openstax.org/books/precalculus-2e/pages/5-key-concepts ; ch7 equations https://openstax.org/books/precalculus-2e/pages/7-key-equations ; sec 6.1 https://openstax.org/books/precalculus-2e/pages/6-1-graphs-of-the-sine-and-cosine-functions
- THOMAS = Thomas 15e contents https://pearson.com/en-us/schools/college-readiness-career-education/ap-honors-electives/ap-products-a-z/mathematics/thomas-calculus-early-transcendentals-15th-edition-2023.html
- PAUL1 https://tutorial.math.lamar.edu/Classes/CalcI/CalcI.aspx ; PAUL2 https://tutorial.math.lamar.edu/Classes/CalcII/CalcII.aspx ; PAULALG https://tutorial.math.lamar.edu/Classes/Alg/Alg.aspx ; PAUL-LIM https://tutorial.math.lamar.edu/Classes/CalcI/TheLimit.aspx
- MIT1801 https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/syllabus/ ; STRANG https://math.mit.edu/~gs/books/ila_toc.html (1993 edition)

## What order do the standard books use, and where does the library deviate?

### Takeaway
Books run: plain idea, working formula, how to compute, then theory/exceptions. The library mostly has the right formulas but (a) puts quantifier definitions and failure cases ahead of the working rule, (b) splits one topic over several tabs, and (c) misses a few standard results (sin x/x, squeeze theorem for functions, average value, sec²x form).

### Cited Findings
- Trig: angles/radians come first, then unit circle, other functions, right-triangle trig (ch 5); periodic functions (ch 6); identities, then equations (ch 7) — [OSP ch5](https://openstax.org/books/precalculus-2e/pages/5-key-concepts), [OSP chapters](https://math.libretexts.org/Bookshelves/Precalculus/Precalculus_2e_(OpenStax))
- Algebra: exponents and radicals; then equations; linear, polynomial, rational inequalities; then absolute-value equations and inequalities. Exponential functions, logs, then exponential equations, then log equations — [PAULALG](https://tutorial.math.lamar.edu/Classes/Alg/Alg.aspx)
- Limits: idea and one-sided/infinite, limit laws with 0/0 techniques and squeeze, continuity with IVT, epsilon-delta last — [OSC1 ch2](https://openstax.org/books/calculus-volume-1/pages/2-key-concepts)
- Paul also puts the formal definition last in the chapter, after a working definition in words — [PAUL1](https://tutorial.math.lamar.edu/Classes/CalcI/CalcI.aspx), [PAUL-LIM](https://tutorial.math.lamar.edu/Classes/CalcI/TheLimit.aspx). Thomas has it earlier (2.3), but still after limits and limit laws (2.2) — [THOMAS](https://pearson.com/en-us/schools/college-readiness-career-education/ap-honors-electives/ap-products-a-z/mathematics/thomas-calculus-early-transcendentals-15th-edition-2023.html)
- L'Hôpital is an application of derivatives: OpenStax 4.8, Thomas 4.5, Paul's applications chapter; MIT teaches it in the last unit — [OSC1 ch4](https://openstax.org/books/calculus-volume-1/pages/4-key-concepts), [THOMAS](https://pearson.com/en-us/schools/college-readiness-career-education/ap-honors-electives/ap-products-a-z/mathematics/thomas-calculus-early-transcendentals-15th-edition-2023.html), [MIT1801](https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/syllabus/)
- Derivatives: definition, derivative as function (differentiable ⇒ continuous, higher order), rules, rates of change, trig, chain, inverse, implicit, exp/log — [OSC1 ch3](https://openstax.org/books/calculus-volume-1/pages/3-key-concepts)
- Applications: OpenStax: related rates, linear approximation, extrema, MVT, graph shape, limits at infinity, optimization, L'Hôpital, Newton — [OSC1 ch4](https://openstax.org/books/calculus-volume-1/pages/4-key-concepts). Thomas likewise: extrema, MVT, monotonicity/first-derivative test, concavity — [THOMAS](https://pearson.com/en-us/schools/college-readiness-career-education/ap-honors-electives/ap-products-a-z/mathematics/thomas-calculus-early-transcendentals-15th-edition-2023.html)
- Integrals: two accepted openings. Area first: Thomas ch 5. Indefinite integral and substitution first, then area and definite: Paul — [THOMAS](https://pearson.com/en-us/schools/college-readiness-career-education/ap-honors-electives/ap-products-a-z/mathematics/thomas-calculus-early-transcendentals-15th-edition-2023.html), [PAUL1](https://tutorial.math.lamar.edu/Classes/CalcI/CalcI.aspx)
- Techniques: parts, trig integrals, trig substitution, partial fractions, other, numerical, improper last — [OSC2 ch3](https://openstax.org/books/calculus-volume-2/pages/3-key-concepts)
- Series: sequences, series, divergence + integral + p-series, comparison, alternating/absolute, ratio and root last (stated once, with absolute values); power series, their properties, then Taylor — [OSC2 ch5](https://openstax.org/books/calculus-volume-2/pages/5-key-concepts), [OSC2 ch6](https://openstax.org/books/calculus-volume-2/pages/6-key-concepts)
- Vectors: coordinates, vectors, dot, cross, lines and planes — [THOMAS ch12](https://pearson.com/en-us/schools/college-readiness-career-education/ap-honors-electives/ap-products-a-z/mathematics/thomas-calculus-early-transcendentals-15th-edition-2023.html). Strang: vectors, lengths and dot products, planes, then matrices — [STRANG](https://math.mit.edu/~gs/books/ila_toc.html)

### Inferences
- Largest deviations: lm1 opens with ε–δ; lm4 (L'Hôpital) sits before derivatives; dv3–dv4 (differentiability theory, 7 cards) precede every application; dv5's first derivative test depends on a card two tabs later (dv7:monotonicity); ratio test appears twice (se5, se6); se9 comes after the Taylor tab that needs it.
- Duplication: c2–c5 repeat dv1–dv2, in4, in5, in7; s4 repeats fn6/fn7; s5 repeats fn3:period; la repeats mec3/mec4.

### Gaps
- Stewart's published contents were not confirmed. A PDF contents list that looks like Stewart (https://eaklibrary.neduet.edu.pk:8443/catalog/bk/books/toc/0-534-37924-9.pdf) names no author; it puts the precise definition 4th in Limits, before Continuity. Do not cite it as Stewart.
- No college geometry book's contents could be read; all g* advice is [GK]/[J].

## Which forms should lead? (tab-by-tab plan)

### Takeaway
Template for each tab: (1) working equation with every symbol defined under it, (2) what it means, (3) how to use it, (4) special cases, (5) formal definition or proof, folded or last. Order below is the plan; anything not named stays as is.

### Cited Findings
Standard forms that differ from, or are missing in, the current cards:
- Pythagorean identities are stated with sec²θ and csc²θ; half-angle formulas with ±√; squared forms (1 ∓ cos 2θ)/2 are listed as reduction formulas — [OSP ch7](https://openstax.org/books/precalculus-2e/pages/7-key-equations)
- Sinusoid: y = A sin(Bx − C) + D, amplitude |A|, period 2π/|B|, phase shift C/B, midline y = D — [OSP 6.1](https://openstax.org/books/precalculus-2e/pages/6-1-graphs-of-the-sine-and-cosine-functions)
- Squeeze theorem, then lim sin θ/θ = 1 and lim (1 − cos θ)/θ = 0, are core limit results — [OSC1 2.3](https://openstax.org/books/calculus-volume-1/pages/2-3-the-limit-laws)
- Substitution uses u: ∫f(g(x))g′(x)dx = ∫f(u)du. FTC is "Part 1" (derivative of the area function) and "Part 2" (F(b) − F(a)). The chapter also lists the mean value theorem for integrals, net change, and ∫ln x dx = x ln x − x + C — [OSC1 ch5](https://openstax.org/books/calculus-volume-1/pages/5-key-equations)
- Ratio test uses ρ = lim|aₙ₊₁/aₙ| — [OSC2 ch5](https://openstax.org/books/calculus-volume-2/pages/5-key-concepts)
- "Concave up / concave down" are the terms used — [OSC1 4.5](https://openstax.org/books/calculus-volume-1/pages/4-5-derivatives-and-the-shape-of-a-graph)
- Dot product: u·v = u₁v₁ + u₂v₂ + u₃v₃ = ‖u‖‖v‖cos θ; then angle, projection, cross product, line r = r₀ + tv, plane a(x−x₀)+b(y−y₀)+c(z−z₀)=0 — [OSC3](https://openstax.org/books/calculus-volume-3/pages/2-key-equations)

### Inferences
(Order and lead choices follow the sources above; wording, merges and drops are [J].)

**TRIG — tab order: s3 radians, s2 circle, s5 period, s1 identities, s4 inverse, s6 equations.**
- s3: lead `180° = π rad`, then `rad = deg · π/180`; common-angle table; arc length `s = rθ` (θ in radians; define s, r).
- s2: circle (`x = cos θ, y = sin θ`), exact values, signs, reference angles; "where tan sits" last (optional). Tool after exact values.
- s5: one card; merge into fn3 or keep as a one-liner: `sin(θ+2π)=sin θ`, `tan(θ+π)=tan θ`.
- s1: quotient/reciprocal first (they define tan, cot, sec, csc), Pythagorean (`1+tan²θ = sec²θ = 1/cos²θ`), even/odd + co-function, sum/difference, double angle, half angle. Fold "what an identity is" into the tab intro. Half-angle card: lead `sin²x = (1−cos 2x)/2`, `cos²x = (1+cos 2x)/2` (used in integrals); ±√ form below.
- s4: keep one table (input, output range). Merge "one answer, not all" into s6 as its opening line.
- s6: lead with `sin x = k`, `cos x = k`, `tan x = k`; special cases second; tool last.

**ALGEBRA — a2 split is fine; a1 before a2 is a small deviation, keep.**
- a1: definition, equations, properties (move triangle inequality to end).
- a2: notation, ×/÷ by a number, quadratic, unknown-sign/rational (sign chart), absolute value, square roots last. 
- a3: fold both cards into a2 as one card "AND = overlap, OR = union"; place it second.

**GEOMETRY [GK/J] — tabs: g1, g2, g5 (similarity) after g2, g3, g4, g6, g7, g8.**
- g2: types, angle sum, exterior angle, area, congruent/similar, triangle inequality and midsegment, special lines last. Heron after `½·base·height` and `½ab sin C`.
- g5: title "Thales' theorem (parallel lines cut proportional sides)". In English texts "Thales' theorem" usually means the right angle in a semicircle; this one is the side-splitter / intercept theorem. Lead `AD/DB = AE/EC`, with DE ∥ BC; two cards can become one.
- g6: Pythagoras, SOH-CAH-TOA, special triangles, law of sines (`a/sin A = b/sin B = c/sin C`; the `= 2R` later), law of cosines, which law, SSA last. Altitude and median-to-hypotenuse facts go last.
- g8: use `(x−h)²+(y−k)²=r²`, centre (h, k), to match the vertex form already on the parabola card. Add the quadratic formula `x = (−b ± √(b²−4ac))/(2a)`: it is mentioned but never stated in any card.

**POWERS / LOGS**
- p1: rules first (`aᵐaⁿ=aᵐ⁺ⁿ`…), then 0/negative/fraction exponents, or keep and merge both; graph; equations; inequalities. p2: `log_a b = c ⇔ aᶜ = b`; add `ln x = log_e x`; rules; change of base as its own line `log_a b = ln b / ln a`; equations; inequalities; "even powers" last.

**PRECALC c***
- Keep c1 (move next to fn1:domain-and-range). Drop c2–c5 as cards; move their unique parts: secant→tangent tool to dv1, derivative playground to dv1, area tool to in7, number e to dv2 exp/log (or p1). If this tab must stay as a school-level intro, keep one summary card per topic only.

**FUNCTIONS — order: fn1 (+c1), fn2, fn4 composition, fn5 inverse, fn3 trig graphs, fn6+fn7 merged, fn8.**
- fn3: lead `y = A sin(Bx + C) + D`, period `2π/|B|`, amplitude |A|, midline y = D, shift `−C/B`; then zeros/max/min; "argument is the angle" as explanation. (Books write Bx − C with shift C/B; keep one sign convention and state it.)
- fn5: definition `f⁻¹(f(x)) = x`, one-to-one, graph. Move the derivative of an inverse to dv2; same for derivatives/integrals of arctan, arcsin, sinh (one card "Inverse trig derivatives" in dv2, one "Integrals giving arcsin/arctan" in in4).
- fn6/fn7: one table for arcsin, arccos, arctan; arcsec/arccot/arccsc to a last card.
- fn8: definitions, identity, derivatives; inverse hyperbolic last.

**LIMITS — order: lm1, lm2, lm3, lm5 (absorbing lm6, lm7), lm8, formal definitions; lm4 moves to Derivatives after dv8.**
- lm1: (1) `lim_(x→a) f(x) = L` in words + graph; value at a is irrelevant; (2) one-sided; (3) infinite limits and limits at infinity in words, with asymptotes `x=a`, `y=L`. Move all ∀ε∃δ lines to one last card "Formal definitions (ε–δ)" covering lm1, lm5 and se1.
- lm2: laws; not-allowed/indeterminate forms; new "Squeeze theorem" card replacing zero-times-bounded (keep that as its corollary; it already is one); "no limits apart" merged into the indeterminate card.
- lm3: plug in; 0/0: factor, conjugate; at infinity: compare degrees; **new card: `lim_(x→0) sin x / x = 1`, `lim_(x→0) (1−cos x)/x = 0`** (x in radians). It is absent from the cards and listed methods, though methods line 1355 uses it. Move the factoring formulas (shortened multiplication) to Algebra and link.
- lm5: `lim_(x→a) f(x) = f(a)`; three conditions; types of discontinuity; intervals; combined/composed functions (one card from lm6+lm7). Proof-type "one is, one isn't" facts last.
- lm8: IVT; root corollary. Good; merge into one card.
- lm4: lead with `lim f/g = lim f'/g'` for 0/0 or ∞/∞; the conditions list goes below.

**DERIVATIVES — order: dv1, dv2, dv13, dv3 (absorbing dv4), dv9, dv10, dv6+dv5, dv7, dv8, L'Hôpital, dv11, dv12.**
- dv1: lead `f'(x) = lim_(h→0) (f(x+h) − f(x))/h`; meaning (slope, rate, notation y', dy/dx); then tangent line `y = f(a) + f'(a)(x − a)`; the `x→a` form second. Add f'' here in one line (now first defined in dv8, but used in dv13).
- dv2: powers, product/quotient, trig, exp/log, chain rule, inverse trig, log differentiation. Lead `(tan x)' = sec²x = 1/cos²x`; add `(sec x)' = sec x tan x`, used by in10. Generic "with inner g" lines only after the chain rule. n-th-root formula: drop, it is the power rule.
- dv3: `differentiable ⇒ continuous`, where it fails, one-sided derivatives; "limit of the derivative" + "formula undefined" merged last. dv4's rule card repeats dv2: drop; keep only its counterexamples, one line each.
- Extrema: new order critical points → closed-interval recipe (evaluate f at critical points and ends; now only a method) → EVT → Fermat. Definitions in words (`f(x) ≤ f(a)` for x near a), no ∃δ. "Infinity at both ends" last.
- dv7: MVT `f'(c) = (f(b)−f(a))/(b−a)`, Rolle as case f(a)=f(b); failure examples merged; roots card last. **Move `f'>0 ⇒ increasing` to open the next tab**, followed by first derivative test, concavity, inflection, second derivative test. That removes the forward reference.
- dv8: use "concave up (convex)" / "concave down (concave)" throughout. Inequalities from convexity last.
- dv9: implicit first, then `L(x) = f(a) + f'(a)(x − a)`, then `dy = f'(x)dx`.
- dv10–dv12 one card each: fine; optimization may join extrema.

**INTEGRALS — order below (indefinite-first, as Paul; closest to what exists).**
1. in1+in3+in4: `∫f dx = F + C`; table (power, 1/x, sin, cos, eˣ, aˣ, sec², 1/(1+x²), 1/√(1−x²)); sum/constant rules; linear inside `(1/a)F(ax+b)` as one card replacing three separate ones.
2. Definite integral: area idea, `∫_a^b f dx = lim Σ f(cᵢ)Δx`, properties, bounds (in8). Merge "integral sign" and "what dx means"; upper/lower (Darboux) sums last, as formal detail.
3. in2: lead `∫_a^b f(x)dx = F(b) − F(a)` (FTC Part 2, Newton–Leibniz), then Part 1 `d/dx ∫_a^x f(t)dt = f(x)`. Books put Part 1 first; working formula first suits this student [J]. Add **average value `f_avg = (1/(b−a))∫_a^b f dx`** (missing).
4. in5: write with u, `u = g(x), du = g'(x)dx`. Library mixes t (in5, c3) with u (in10, in13): use u everywhere.
5. in7: area above axis, area between curves, symmetry.
6. in6: `∫u dv = uv − ∫v du` (same as current u, v' form; show both); add `∫ln x dx = x ln x − x + C`.
7. in10, in11, in12, in13, in14, in9 (improper goes last of the techniques; p-integral before comparison).
8. in15, in16, in17, in18. in18: separable, growth `y = y₀e^(kt)`, then linear; cooling with it.

**SERIES — order: se1, se2, se3, tests, se7, se9, se8.**
- se1: lead `lim aₙ = L` in words; ε–N to the formal card. Split the overloaded limit-laws card: laws / squeeze. "Even and odd places" last.
- se2: bounded + monotone ⇒ converges first; the three tests after it as "how to check".
- se3: partial sums, geometric `Σ_(n=0)^∞ arⁿ = a/(1−r)`, telescoping, harmonic, algebra. Fine.
- Tests, one flow: divergence, integral, p-series, comparison, limit comparison, alternating, absolute/conditional, ratio, root. **Merge se5:ratio-test with se6:ratio-test** into one with |uₖ₊₁/uₖ|. Bounded partial sums: drop to a line under the integral test.
- Notation: aₙ with index n everywhere; now uₖ, aₖ, aₙ are all used.
- se7, then se9:term-by-term, then se8 opening with `f(x) = Σ f⁽ⁿ⁾(a)/n! (x−a)ⁿ`, standard table, polynomials, remainder, approximation, hard integrals last.

**VECTORS — la1 and la2 interleave better as one path.**
- What a vector is; components `v = (v₁, v₂, v₃)`, from two points; magnitude; add/scale (arrow + components on one card); unit vector; dot product (component form first, then |a||b|cos θ); angle and perpendicular; then collinear, linear combinations/basis, facts in shapes last.
- Missing standard: projection `((a·b)/|a|²)a`; cross product (only in mec4): link it. Lines/planes only if the course covers them. No matrices exist in la*: call the tab "Vectors", not "Linear algebra".

### Gaps
- Unknown which course/book the student follows; cards say "the book" (fn6, fn7), whose arcsec range and `u_k` series notation may be deliberate. Ask before changing those.

## Mathematical errors in the current cards

### Takeaway
I read every card in scope: no wrong headline formula. Found one false edge case, several missing conditions, and probable lost superscripts.

### Cited Findings
- None needed: checks below are by direct reasoning, not from a source.

### Inferences
Fix:
1. a2:4-absolute-value-inequalities — "k ≤ 0: no solution" plus "with ≤ the same" is false: `|E| ≤ 0` gives `E = 0`. Same gap in a2:3 for `√f ≤ 0` (gives f = 0).
2. c2:increasing-decreasing — calls any point with f' undefined "critical"; dv5 correctly requires a point of the domain. `1/x²` changes direction at 0, which is not a critical point. Align with dv5.
3. in18:separable — dividing by h(y) loses constant solutions h(y)=0; its example `y' = xy²` omits `y = 0`.
4. s2:where-tan-sits — for quadrants II, III the radius must be extended backwards to reach x = 1.
5. g8 circle — expanded form is a circle only if `D² + E² − 4F > 0`.
6. a2:quadratic — one-root (double root) case missing.
7. lm2 — `L/0 = ±∞` stated as a result; the two-sided limit may not exist (`1/x` at 0). Say "one-sided limits are ±∞ if the denominator keeps one sign".
8. fn7 — title lists arccsc but the table has none. p1 — needs `a ≠ 0` for a⁰, and `a ≥ 0` for even roots. g7 — `m₁m₂ = −1` excludes vertical/horizontal pairs. fn8 — `(cosh⁻¹x)'` needs x > 1.
9. se2:monotone-convergence — lower bound is called M here but m two cards earlier.

Check in the live page (may be only text-extraction damage): `1∞`, `00`, `∞0` (lm2, lm4) should be 1^∞, 0⁰, ∞⁰; `fg = eg·ln f` (lm4), `(fg)' = fg·(…)`, `(ef)'`, `(af)'` (dv2), `ecos x` (lm7) lost their superscripts.

Not errors but confusing:
- in17 `p = ρh` with ρ = weight density. OpenStax's hydrostatic formula also has no g ([OSC2 ch2](https://openstax.org/books/calculus-volume-2/pages/2-key-equations)), but in physics tabs ρ is mass density. Write `P = ρgh`, `F = ∫ρg h w(h) dh`.
- S is used for area in geometry, partial-sum total in series and surface area in integrals; A is more usual for area [GK].
- arcsec range [0,π/2)∪[π,3π/2) is consistent with its derivative as written; other books use [0,π] with 1/(|x|√(x²−1)) [GK].

### Gaps
- The card dump cuts explanations at about 230 characters, so errors later in explanations would be missed. Methods were only searched, not proofread.
- Reordering breaks numbered cross-references inside cards ("Derivatives › 7", "Limits › 8", "2.6", "concepts 6–7"). Update these, or switch to card names.
