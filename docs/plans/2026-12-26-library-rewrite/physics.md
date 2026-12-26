# Physics: standard college order and equations

Tags: **[GK]** = general knowledge, not checked against a source in this session. "UP1/2/3" = OpenStax University Physics volumes 1/2/3. Library card ids are given as in current_outline.txt.
Scope limit: the explanation lines in current_cards.txt are cut at about 240 characters, so "missing" below means "not in the card's formula line or the visible text".

## 1. Work and energy: order, precedent, sequence

### Takeaway
The student's order is sound and has direct precedent. MIT 8.01 teaches W = F_x Δx first and brings in the dot product four sections later; the Giancoli-style algebra deck writes W = F∥ d = Fd cos θ in one line and goes straight to kinetic energy. The one condition: F∥ must be defined as a signed component (negative when it opposes the motion), otherwise friction comes out wrong.

### Cited Findings
**Component first**
- MIT 8.01 ch. 13: kinetic energy (13.2), work of a constant force W = F_x Δx (13.4), non-constant force W = ∫F_x dx (13.5), work-energy theorem (13.6), power P = F_x v_x (13.7), and only then the scalar product (13.8). Cosine first appears in a worked example in 13.4 as a way of finding F_x. — [MIT OCW ch. 13](https://www.ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/mit8_01scs22_chapter13.pdf)
- UCF PHY2048 ch. 7 slides: K = ½mv², then W = F_x d, then W = F·d = Fd cos φ, theorem, gravity, spring/variable force, power, potential energy. The deck names no book. — [UCF slides](https://physics.ucf.edu/~roldan/classes/phy2048-ch7_sp12.pdf)

**Both in one line**
- Lecture deck with the Giancoli algebra-book chapter 6 layout: W = F∥ d = Fd cos θ. Order: work by a constant force; kinetic energy and work-energy principle; potential energy; conservative/nonconservative forces; mechanical energy; other forms of energy; dissipative forces; power. The deck does not name the book (its file name suggests it). — [slides](https://www.slideshare.net/slideshow/lecture-ch-06/518876)

**Cosine first**
- OpenStax College Physics 7.1: describes work in words as the force component along the motion times distance, but the first equation has cos θ. No F∥ symbol. — [7.1](https://openstax.org/books/college-physics-2e/pages/7-1-work-the-scientific-definition)
- UP1 ch. 7: opens with dW = F·dr = |F||dr| cos θ and the path integral; then friction, gravity, spring; then K; theorem; power. — [UP1 ch. 7 equations](https://openstax.org/books/university-physics-volume-1/pages/7-key-equations)
- Giancoli calculus edition, ch. 7 slides: W = Fd cos θ (component stated in words), dot product, varying force, then K and the theorem. — [UML slides](https://faculty.uml.edu/chandrika_narayan/Teaching/documents/Lecture_Ch07.pdf)
- Young & Freedman 13e, ch. 6 slides: W = Fs cos φ; gravity; friction; net work; K and theorem; then varying force and springs; power. — [NJIT slides](https://web.njit.edu/~tyson/P111_chapter6.pdf)

**When varying force and springs come**
- After kinetic energy: Young & Freedman (above), and a McGraw-Hill college physics text whose ch. 6 runs work by a constant force, kinetic energy, gravitational PE, variable forces/Hooke, elastic PE, power. The PDF names no title. — [TOC](https://highered.mheducation.com/sites/dl/free/0073529117/663808/detailed_toc.pdf)
- Before the theorem: UP1, Giancoli calculus, MIT (above).

**Potential energy**
- UP1 ch. 8 order: ΔU = −W, U = mgy, U = ½kx², conservative-force test, F = −dU/dl, conservation of K + U. — [UP1 ch. 8 equations](https://openstax.org/books/university-physics-volume-1/pages/8-key-equations)

### Inferences
**Recommended cards** (three tabs kept; current 9 cards become 9)

Tab mec11 "Work and kinetic energy"
1. **Work, kinetic energy and the work-energy theorem** (merge mec11:work lead + mec11:kinetic-energy…)
   - Work: `W = F∥ d`
   - Kinetic energy: `K = ½mv²`
   - Work-energy theorem: `W_net = ΔK = ½mv₂² − ½mv₁²`
   - Define: F∥ = the part of the force along the direction of motion; + if it helps the motion, − if it opposes it, 0 if perpendicular. d = displacement. W_net = work of all forces together.
2. **Force at an angle**: `F∥ = F cos θ`, so `W = Fd cos θ`; one-line vector form `W = F⃗ · d⃗`. Cases θ = 0°, 90°, 180°.
3. **Work of common forces** (new, short): gravity −mgh going up, +mgh going down; kinetic friction −f_k d; normal force on a fixed surface 0; W_net = sum of the works.
4. **Varying force and springs**: area under F∥ against x; `W = ∫ F_x dx`; spring: stretching from 0 to x takes ½kx². Drop the `∑F⃗(r⃗ᵢ)·Δr⃗ᵢ` line from the lead; keep ∫F⃗·dr⃗ as the last line only.

Tab mec12 "Potential energy and conservation"
5. **Gravitational and elastic potential energy** (merge the first and third cards): `U_g = mgh`, `U_s = ½kx²`. Explanation: stored work, ΔU = −W done by that force.
6. **Conservation of mechanical energy**: `K₁ + U₁ = K₂ + U₂` (only gravity/springs do work); `E = K + U`. The library never shows this before/after form as a lead line, yet it is the one used in problems.
7. **Conservative forces**: moved after the equation it justifies, cut short.
8. **When friction acts, and the general law**: `K₁ + U₁ − f_k d = K₂ + U₂`; general `W_nc = ΔE`. Absorb mec14:the-law-of-conservation-of-energy as closing text.

Tab mec14 renamed "Power and efficiency"
9. `P = W/t` (average), `P = F∥ v` (constant force along the motion; missing now), efficiency `= useful energy out / energy in` (moved from mec15). Units W, kWh.

**Why this is sound:** the 1D form is what the theorem's derivation uses (F_net = ma, v² = v₀² + 2ad, multiply by m/2) [GK]; cosine is then just how to get F∥. For constant forces nothing is lost by deferring the integral.

**Traps:** (a) F∥ signed; (b) d is displacement, for friction use path length; (c) the theorem needs *net* work; (d) in F∥ the symbol means parallel to the motion, not parallel to a surface.

### Gaps
- The printed Giancoli, Halliday and Young & Freedman pages were not seen, only lecture decks. The UCF deck's order and φ match Halliday/Resnick/Walker [GK], but the deck does not say so.
- No education-research study comparing the two orders was looked for; the case rests on textbook precedent and logic.

## 2. Every other physics tab: order, lead equations, deviations

### Takeaway
Most equations are correct. The main problems are tab order (projectiles and circular motion far too late, statics before torque), three symbols for torque, reused letters, and a few missing standards: impulse, τ = Iα, conduction rate, first law of thermodynamics, sin(kx − ωt), reactances, Malus, Rayleigh, Rydberg.

### Cited Findings
**Standard chapter order**
- Mechanics: units, vectors, 1D motion, 2D motion (projectile and uniform circular), Newton's laws, applications (friction, drag, centripetal), work and K, PE, momentum, rotation, angular momentum, equilibrium and elasticity, gravitation, fluids, oscillations, waves, sound. — [UP1 contents](https://phys.libretexts.org/Bookshelves/University_Physics/University_Physics_(OpenStax)/Book%3A_University_Physics_I_-_Mechanics_Sound_Oscillations_and_Waves_(OpenStax))
- Heat then E&M: temperature and heat, kinetic theory, first law, second law, charge and field, Gauss, potential, capacitance, current and resistance, DC circuits, magnetic force, sources of B, induction, inductance, AC, EM waves. — [UP2 contents](https://phys.libretexts.org/Bookshelves/University_Physics/University_Physics_(OpenStax)/University_Physics_II_-_Thermodynamics_Electricity_and_Magnetism_(OpenStax))
- Optics and modern: nature of light, geometric optics, interference, diffraction, relativity, photons and matter waves, quantum mechanics, atoms, condensed matter, nuclei, particles. — [UP3 contents](https://phys.libretexts.org/Bookshelves/University_Physics/University_Physics_(OpenStax)/University_Physics_III_-_Optics_and_Modern_Physics_(OpenStax))
- The McGraw-Hill text puts RC circuits and power in the circuits chapter, and wave superposition, reflection, interference, standing waves in that order before sound. — [TOC](https://highered.mheducation.com/sites/dl/free/0073529117/663808/detailed_toc.pdf)

**Standard forms used for the comparison (OpenStax key-equation pages)**
- [2D motion](https://openstax.org/books/university-physics-volume-1/pages/4-key-equations): R = v₀² sin 2θ₀/g; T_tof = 2v₀ sin θ₀/g; a_C = v²/r.
- [Force applications](https://openstax.org/books/university-physics-volume-1/pages/6-key-equations): f_s ≤ μ_s N; f_k = μ_k N; F_c = mv²/r; Stokes 6πrηv.
- [Momentum](https://openstax.org/books/university-physics-volume-1/pages/9-key-equations): p = mv; impulse J = F_ave Δt = Δp; centre of mass is in this chapter.
- [Rotation](https://openstax.org/books/university-physics-volume-1/pages/10-key-equations): ω = dθ/dt, α, constant-α set, K = ½Iω², τ = r × F, Στ = Iα. [Angular momentum](https://openstax.org/books/university-physics-volume-1/pages/11-key-equations): L = Iω, dL/dt = Στ.
- [Fluids](https://openstax.org/books/university-physics-volume-1/pages/14-key-equations): F₁/A₁ = F₂/A₂; p = p₀ + ρgh; A₁v₁ = A₂v₂; Bernoulli.
- [Oscillations](https://openstax.org/books/university-physics-volume-1/pages/15-key-equations): x = A cos(ωt + φ); ω = √(k/m).
- [Waves](https://openstax.org/books/university-physics-volume-1/pages/16-key-equations): k = 2π/λ; y = A sin(kx ∓ ωt + φ); √(F_T/μ). [Sound](https://openstax.org/books/university-physics-volume-1/pages/17-key-equations): v in air 331√(T/273); combined Doppler f_o = f_s(v ± v_o)/(v ∓ v_s); beats.
- [Heat](https://openstax.org/books/university-physics-volume-2/pages/1-key-equations): ΔL = αLΔT; Q = mcΔT; Q = mL; P = kA(T_h − T_c)/d; radiation. [Gases](https://openstax.org/books/university-physics-volume-2/pages/2-key-equations): pV = nRT = Nk_BT; K̄ = (3/2)k_BT; v_rms = √(3RT/M).
- [Potential](https://openstax.org/books/university-physics-volume-2/pages/7-key-equations): U = kqQ/r; ΔU = qΔV; V = kq/r. [Capacitance](https://openstax.org/books/university-physics-volume-2/pages/8-key-equations): C = Q/V, ε₀A/d, U_C = ½CV². [Current](https://openstax.org/books/university-physics-volume-2/pages/9-key-equations): V = IR, R = ρL/A, P = IV (power is in this chapter, before DC circuits).
- [Magnetic force](https://openstax.org/books/university-physics-volume-2/pages/11-key-equations): F = qvB sin θ; r = mv/qB; τ = μ × B, μ = NIA. [Sources](https://openstax.org/books/university-physics-volume-2/pages/12-key-equations): Biot-Savart, wire, loop, Ampère, solenoid. [Induction](https://openstax.org/books/university-physics-volume-2/pages/13-key-equations): ε = −N dΦ/dt; Blv. [AC](https://openstax.org/books/university-physics-volume-2/pages/15-key-equations): X_C = 1/(ωC); X_L = ωL; Z.
- [Geometric optics](https://openstax.org/books/university-physics-volume-3/pages/2-key-equations): 1/d_o + 1/d_i = 1/f; m = −d_i/d_o; lensmaker with (1/R₁ − 1/R₂). [Interference](https://openstax.org/books/university-physics-volume-3/pages/3-key-equations): d sin θ = mλ; y_m = mλD/d. [Diffraction](https://openstax.org/books/university-physics-volume-3/pages/4-key-equations): a sin θ = mλ; θ = 1.22λ/D.
- [Relativity](https://openstax.org/books/university-physics-volume-3/pages/5-key-equations): Δt = γΔτ; L = L₀/γ; p = γmu; E = γmc²; K = (γ − 1)mc². [Photons/Bohr](https://openstax.org/books/university-physics-volume-3/pages/6-key-equations): K_max = hf − φ; Rydberg; L = nħ; λ = h/p; ΔxΔp ≥ ħ/2. [Nuclear](https://openstax.org/books/university-physics-volume-3/pages/10-key-equations): Δm = Zm_p + (A − Z)m_n − m_nuc; N = N₀e^(−λt); T½ = 0.693/λ; activity A.

### Inferences
**Recommended mechanics tab order**
mec1 units → mec3 (+mec4) vectors → mec2 1D motion → mec8 projectiles → mec5 Newton → mec7 friction/slopes/pulleys → mec17 circular motion → mec11 → mec12 → mec14 → mec16 momentum → mec18 rotation (+ torque from mec15) → mec9 equilibrium and elasticity (+ lever) → mec6 gravitation (+ satellites) → mec10 fluids (+ mec20) → mec19 oscillations.
If the vectors-first jump feels heavy, mec2 before mec3 is also common [GK]. The current worst cases: projectiles after friction, circular motion after momentum, statics and fluids before work.

**Tab by tab**

| Tab | Card order | Lead equation(s) | Move / merge / drop |
|---|---|---|---|
| mec1 | SI units; prefixes; area/volume; dimensions | none | Merge first two cards. Fine otherwise |
| mec2 | x, v, a; constant velocity; constant acceleration; free fall; graphs | v = v₀ + at; x = x₀ + v₀t + ½at²; v² = v₀² + 2a(x − x₀) | Graphs last. Write the third as v² = v₀² + 2aΔx. Absorb mec8:throwing-straight-up into free fall (same content twice) |
| mec3 + mec4 | scalars/vectors; components; adding; dot; cross; r, v, a vectors | A_x = A cos θ, A_y = A sin θ; A = √(A_x² + A_y²); A⃗·B⃗ = AB cos θ; \|A⃗×B⃗\| = AB sin θ | Merge tabs. One angle letter (α in dot, θ in cross now). Cross-product components go last |
| mec5 | first law; second; mass, force, newton; weight; third | ΣF⃗ = ma⃗; W → F_g = mg | Move mec6:mass-and-weight here. ma is stated in two cards: keep once |
| mec6 | universal gravitation; g; satellites; potential energy | F = Gm₁m₂/r²; g = GM/R²; v = √(GM/r) | Density goes to mec10. Add U = −GMm/r [GK] if the course needs it |
| mec7 | free-body and normal; friction; slope; tension; Hooke's law | f_k = μ_k N; f_s ≤ μ_s N; N = mg cos θ | Lead the slope with components mg sin θ and mg cos θ, results after. Bring Hooke F = −kx here, one card only (now in mec9, mec12 and mec19) |
| mec8 | projectile motion; reference frames | x = (v₀ cos θ)t; y = (v₀ sin θ)t − ½gt²; v_y = v₀ sin θ − gt | θ not α. Add time of flight and range |
| mec9 | equilibrium: ΣF = 0 and Στ = 0; lever; stress/strain | ΣF⃗ = 0, Στ = 0; Y = (F/A)/(ΔL/L) | Now has rigid bodies without torque, which is only defined six tabs later. Merge with mec15 |
| mec10 | density; pressure; depth; atmospheric; Pascal; Archimedes; viscosity | P = F/A; P = P₀ + ρgh; F₁/A₁ = F₂/A₂; F_B = ρ_fluid V g | S/s for areas is unusual. Merge mec20 (terminal velocity). Add continuity and Bernoulli only if in the course |
| mec15 | dissolve | τ = rF sin θ | Lever and torque → mec9/mec18; efficiency → mec14. Its R and E clash with radius and energy |
| mec16 | momentum and impulse; conservation; collisions; perfectly inelastic; centre of mass | p⃗ = mv⃗; F⃗Δt = Δp⃗; m₁v₁ + m₂v₂ = m₁v₁′ + m₂v₂′ | Impulse missing from the formulas. Replace V-before/v-after with primes. Split the four-topic card: keep inelastic; plane and changing mass short. Bring in centre of mass from mec18 |
| mec17 | T, f, ω, v; centripetal acceleration; centripetal force; rotating frames | v = 2πr/T = ωr; a_c = v²/r; F_c = mv²/r | a_c, a_t rather than a_R, a_T; r rather than R. Satellites → mec6. Fictitious forces last and short (merge with mec8 frames) |
| mec18 | ω and α; torque; moment of inertia; Στ = Iα; ½Iω²; angular momentum | τ = rF sin θ; Στ = Iα; K = ½Iω²; L = Iω; L⃗ = r⃗ × p⃗ | Biggest repair after work/energy. Now opens with energy, torque comes fourth, τ = Iα is not a formula line. Use τ and L throughout |
| mec19 | F = −kx; x(t), ω, T; v and a; energy; pendulum | x = A cos(ωt + φ); ω = √(k/m); T = 2π√(m/k); T = 2π√(L/g) | Put the period up front, the differential equation after as explanation. Merge first two cards |
| mec13 | temperature and heat; Q = mcΔT; latent heat; conduction; molecular picture | Q = mcΔT; Q = mL; Q/t = kAΔT/L | Conduction is described but its equation is missing. Expansion ΔL = αLΔT and first law ΔU = Q − W are also absent: one card each if in the course. Kelvin conversion belongs here. Heat of combustion: one line |
| mod2 | (mole, from mod1); gas laws; kinetic theory | PV = nRT; P₁V₁/T₁ = P₂V₂/T₂; ½m⟨v²⟩ = (3/2)k_BT; v_rms = √(3RT/M) | Mole must come before n is used. P = ⅓ρ⟨v²⟩ after, as derivation |
| wav1–2 | what a wave is; types; λ, f, T, A; travelling wave; string speed; intensity | v = λf; y = A sin(kx − ωt), k = 2π/λ, ω = 2π/T; v = √(F_T/μ); I = P/A | The k, ω form is missing. The 2π(x/λ − t/T) form is correct: keep as explanation. Wave equation last. Dispersion, group velocity and deep water: one optional line |
| wav6a, 4, 5 | superposition and interference; reflection; standing waves | ΔL = nλ; ΔL = (n + ½)λ; f_n = nv/2L; f_n = nv/4L (odd n) | Move superposition from wav1 to sit with interference |
| wav3 | speed; pitch; decibels; pipes; Doppler | v ≈ 343 m/s at 20 °C [GK]; β = 10 log(I/I₀); f_o = f_s(v ± v_o)/(v ∓ v_s) | Put Sound after standing waves: overtones and pipes need them. Lead with the air value, √(B/ρ) second. One Doppler line instead of two |
| wav6 slits/diffraction, wav4 refraction | — | — | Duplicated in opt5 and opt2. Keep in optics, link from waves |
| opt1 | spectrum; speed of light | c = λf; v = c/n | "Particle or wave?" down to one line; mod5 covers it |
| opt2 | reflection; plane mirrors; refractive index; Snell; total internal reflection | θ_i = θ_r; n = c/v; n₁ sin θ₁ = n₂ sin θ₂; sin θ_c = n₂/n₁ | n is used in Snell before its own card. θ₃ for reflection is odd |
| opt3 | equation and signs; mirrors; lenses | 1/d_o + 1/d_i = 1/f; m = h_i/h_o = −d_i/d_o; f = R/2 | s and p are the worst symbols in optics: p here is the image, while many texts use p for the object [GK]. Put the sign table in the first card. Lensmaker last |
| opt4 | eye/camera; magnifier; microscope; telescope | M = 25 cm/f; M = f_obj/f_eye | Merge microscope and telescope if space is needed |
| opt5 | two slits; grating; single slit; resolution; thin films; polarization | d sin θ = mλ; y = mλL/d; a sin θ = mλ (dark); θ = 1.22λ/D; I = I₀cos²θ [GK] | Rayleigh and Malus missing. m for order, a for slit width. Single slit deserves a formula line |
| elm1–2 | charge; Coulomb; field; field lines; uniform field; extended charges | F = k\|q₁q₂\|/r²; E⃗ = F⃗/q; E = k\|Q\|/r² | Merge elm1 to two cards. Use Q for the source, q for the test charge. Line/sheet results appear again in elm3: keep there |
| elm3 | flux; Gauss; results; conductors | Φ = EA cos θ; ∮E⃗·dA⃗ = Q_enc/ε₀ | State the integral, not just Φ = Q/ε₀. Good order |
| elm4 | potential energy; potential; E and V | U = kqQ/r; V = U/q; ΔU = qΔV; V = kQ/r; E = V/d | Lead field card with E = V/d, then −dV/dx |
| elm5 + elm9 | capacitance; plates; series/parallel; energy; dielectric | C = Q/V; C = ε₀A/d; U = ½CV² | Same definition and energy appear twice: merge, place right after elm4. U not W. Isolated sphere: one line |
| elm6 + elm8 | current; Ohm; resistivity; power | I = Q/t; V = IR; R = ρL/A; P = IV = I²R = V²/R | Lead V = IR, not I = V/R. Power joins here, before circuits. Materials card: trim |
| elm7 | series/parallel; emf and r; Kirchhoff; RC; meters | R = R₁ + R₂; 1/R = 1/R₁ + 1/R₂; V = ε − Ir; ΣI_in = ΣI_out; ΣΔV = 0 | RC moves here from elm9 |
| elm10–11 | magnets; force on charge; circle; force on wire; torque | F = qvB sin θ; r = mv/(qB); F = ILB sin θ; τ = NIAB sin θ | Merge tabs. Size before the cross product. "N = NIAB sin θ" uses N twice for different things: must be τ |
| elm12 | straight wire; two wires; loop and solenoid; Ampère | B = μ₀I/(2πr); F/L = μ₀I₁I₂/(2πd); B = μ₀nI; ∮B⃗·dl⃗ = μ₀I_enc | Results before Ampère is fine. Biot-Savart only if in the course |
| elm13 | flux; Faraday/Lenz; motional emf; generator; inductance | Φ_B = BA cos θ; ε = −N ΔΦ_B/Δt, then the derivative; ε = BLv; ε = −L dI/dt; U = ½LI² | N belongs in the equation. Φ not φ. Inductance formulas belong in the formula lines |
| elm14 | rms; reactances; transformer | V_rms = V₀/√2; X_L = ωL; X_C = 1/(ωC); V₂/V₁ = N₂/N₁ | Reactances missing; Z = √(R² + (X_L − X_C)²) next |
| elm15 | Maxwell; EM waves; matter | c = 1/√(μ₀ε₀); E = cB | List the four equations once as a table. Spectrum overlaps opt1 |
| mod1, mod3 | atoms; electron; nucleus and isotopes | n = m/M | Merge. Mole → before mod2. Electrolysis: last or drop, absent from the OpenStax equation lists checked |
| mod4 | postulates; time and length; energy and momentum | γ; Δt = γΔt₀; L = L₀/γ; E = γmc²; E₀ = mc²; K = (γ − 1)mc² | Subscript 0 for proper values instead of primes, which usually mean "other frame". History card: drop or fold in |
| mod5 | photon; photoelectric; duality | E = hf = hc/λ; K_max = hf − φ; p = h/λ | φ for work function, not W. p = h/λ into the formula line |
| mod6 | spectra; Bohr; many-electron | 1/λ = R(1/n_f² − 1/n_i²); E_n = −13.6 eV/n²; hf = E_i − E_f | "A simple formula" is mentioned but not given: add Rydberg |
| mod7 | matter waves; wave function; quantum numbers | λ = h/p; Δx Δp ≥ ħ/2 | Current h/(4π) form is equal; ħ/2 is the usual one |
| mod8 | structure; mass defect and binding | Δm = Zm_p + Nm_n − M; E_b = Δm c² | Mass defect formula missing. Models: shorten |
| mod9 | decay types; decay law | N = N₀e^(−λt); T½ = ln 2/λ; activity = λN | A for activity clashes with mass number; keep R and say so |
| mod10 | fission/fusion; particles | E = Δm c² | Fine |

**Errors and risky statements found**
1. mod3 nucleus card: "10⁻¹⁴ m across (a hundred-thousandth of the atom)". With an atom of about 10⁻¹⁰ m that ratio is 1/10,000. Fix one number or the other. (Arithmetic; atom size [GK])
2. mod2: `v̄²` described as the mean of the squares. As written it reads as the square of the mean, which is a different number. Write ⟨v²⟩ or v_rms².
3. elm4: `W = qΔV` has no agent. It is the work done *against* the field; the field's own work is −qΔV. Lead with ΔU = qΔV.
4. elm11: torque `N = N I A B sin θ`, one letter with two meanings in the same equation.
5. elm14: P = I_rms V_rms holds for a resistor only; UP2 has a cos φ factor in general. Say "resistor" in the formula line.
6. opt5 thin films: conditions hold when only one of the two reflections flips (film with lower-index material on both sides, such as a soap bubble); swap them otherwise. State it. [GK]
7. opt3 lensmaker: plus sign is valid only with its own convention (bulging face positive). Standard is (1/R₁ − 1/R₂). Not wrong, but it will clash with a course.
8. mec20: Stokes' drag law is usually dated 1851, not 1845. [GK, check]
9. opt2: "left and right swapped" is loose; a mirror swaps front and back. [GK]
10. elm2: q is both the test charge (E = F/q) and the source (E = kq/r²).

**Letters used for several things** (cause of much of the "unclear symbols" complaint)
- W: work, weight, work function, stored energy → W only for work; mg or F_g; φ; U.
- N: normal force, torque, turns, newton → N normal and turns only; τ for torque.
- Torque: M in mec15, N⃗ in mec18, N in elm11 → τ.
- Angular momentum: J in mec18, L in mod6 → L.
- S or s: displacement, area, object distance, relative density → d or Δx; A; d_o.
- E: energy, field, efficiency → η or "eff" for efficiency.

### Gaps
- The library says "the book" writes torque as M and angular momentum as J. If his exams follow that book, keep one line "your book writes J" on those cards. Which book it is was not established.
- OpenStax key equations were not read for UP1 ch. 1–3, 5, 12, 13; UP2 ch. 3–6, 10, 14, 16; UP3 ch. 1, 7–9, 11. Claims there rest on chapter lists or [GK].
- No Halliday, Giancoli or Young & Freedman full contents list was opened; the non-energy tabs rest mainly on OpenStax plus one McGraw-Hill TOC.

## 3. Symbols and SI units in the lead equations (work and energy tabs)

### Takeaway
Use one symbol set across the three tabs and define every symbol on the card where it first appears.

### Cited Findings
- W = Fd cos θ and 1 J = 1 N·m: [Giancoli slides](https://faculty.uml.edu/chandrika_narayan/Teaching/documents/Lecture_Ch07.pdf). 1 W = 1 J/s, 1 kWh = 3.6 × 10⁶ J: [Young & Freedman slides](https://web.njit.edu/~tyson/P111_chapter6.pdf). Symbols K, U, k, P: [UP1 ch. 7](https://openstax.org/books/university-physics-volume-1/pages/7-key-equations), [ch. 8](https://openstax.org/books/university-physics-volume-1/pages/8-key-equations).

### Inferences
Table compiled from the above; plain-word names and unit reductions are [GK].

| Symbol | Name | SI unit | Note |
|---|---|---|---|
| W | work | J = N·m = kg·m²/s² | scalar; can be negative |
| W_net | net (total) work | J | sum over all forces |
| F | force (magnitude) | N = kg·m/s² | |
| F∥ | force component along the motion | N | signed; = F cos θ |
| d | displacement | m | some books use s or Δx |
| θ | angle between force and displacement | ° or rad | not the slope angle |
| K | kinetic energy | J | also KE, E_k |
| m | mass | kg | |
| v, v₁, v₂ | speed; before, after | m/s | |
| Δ | change: final − initial | – | |
| U_g | gravitational potential energy | J | also PE, E_p |
| g | acceleration of gravity, 9.8 | m/s² | |
| h | height above a chosen zero level | m | |
| U_s | elastic potential energy | J | |
| k | spring constant | N/m | |
| x | stretch or compression from natural length | m | |
| E | mechanical energy, K + U | J | |
| f_k | kinetic friction force | N | = μ_k N |
| W_nc | work of nonconservative forces | J | friction: −f_k d |
| P | power | W = J/s | the unit W is not the symbol W |
| t | time taken | s | |
| efficiency | useful energy out ÷ energy in | none | 0 to 1, or % |

### Gaps
- None for this table beyond the [GK] marks.
