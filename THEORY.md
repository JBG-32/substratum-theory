# The Substratum Theory: A Model of Exo-Dimensional Projection Mechanics

**Classification**: Speculative Theoretical Framework (not peer-reviewed physics)
**Version**: v3.1 — Eight-torus benchmark
**Date**: November 2026
**Author**: Juan Hinojosa. Earlier versions were developed with assistance from Claude. Codex assisted with the v3.1 calculations, checks and revision.

---

## How to read this document

The following labels distinguish the status of claims. A mathematical construction can be internally consistent while its identification with nature remains open.

| Tag | Meaning |
|-----|---------|
| **ESTABLISHED** | Standard published mathematics, physical results under their stated assumptions, or reported measurements. |
| **OUR HYPOTHESIS** | The proposed interpretation of the hidden dimensions and any additional physical postulates it would require. |
| **SPECULATIVE** | Interpretive and philosophical proposals for which no operational test has been specified. |
| **MODEL RESULT** | A consequence of the action, boundary conditions and geometry specified in the v3.1 benchmark. |

The [eight-torus calculation](TORUS_MODEL.md) gives the assumptions, equations and results for the new benchmark. Its [executable checks](tools/torus_checks.py) complement the [v3.0 sanity checks](tools/equation_checks.py), which test selected units, index contractions, limits and numerical examples. Neither script verifies the interpretation of a coordinate.

---

## Abstract

**OUR HYPOTHESIS.** I propose that observable four-dimensional reality is a projection of a twelve-dimensional structure. I call it the **Substratum**. I assign probability, relational binding, observer coupling, recursion and origin to its eight hidden directions. A physical theory of those assignments would have to identify what changes in an observable when a particular role is active.

**MODEL RESULT.** Version 3.1 tests a tractable case: twelve-dimensional Einstein gravity with one canonical massless scalar, eight periodic spatial directions and vanishing bulk cosmological constant. Both a flat vacuum and a time-dependent solution with nonzero scalar stress satisfy all components of the bulk equations. At equal radius the first two excited scalar mass shells about the flat vacuum have multiplicities 16 and 112. Their ratio, seven, follows from the number of equal compact directions. Relabelling those directions leaves the spectrum invariant. The model supplies no dynamics for consciousness, probability or the other role assignments, and predicts no value for the radii. [Full calculation and scope](TORUS_MODEL.md)

---

## Table of Contents

1. [The Dimensional Stack](#part-i-the-dimensional-stack)
2. [The Nature of the Simulators](#part-ii-the-nature-of-the-simulators)
3. [From 12 Dimensions to 4: The Projection Mechanism](#part-iii-from-12-dimensions-to-4-the-projection-mechanism)
4. [Quantum Mechanics in the Substratum Picture](#part-iv-quantum-mechanics-in-the-substratum-picture)
5. [The Rendering Process, Planck Scale, and the Speed of Light](#part-v-the-rendering-process-planck-scale-and-the-speed-of-light)
6. [Consciousness and the Observer-Lock](#part-vi-consciousness-and-the-observer-lock)
7. [Accessing the Higher Dimensions](#part-vii-accessing-the-higher-dimensions)
8. [Proposed observational tests](#part-viii-proposed-observational-tests)
9. [Philosophical Claims (Not Predictions)](#part-ix-philosophical-claims-not-predictions)
10. [Implications](#part-x-implications)
11. [Known Limitations and Open Problems](#part-xi-known-limitations-and-open-problems)
12. [References](#references)
13. [Changelog](#changelog)

---

## Part I: The Dimensional Stack

### 1.1 The 12-Dimensional Substratum

**OUR HYPOTHESIS.** Our universe is embedded within a 12-dimensional structure:

| Dimensions | Function (hypothesised) |
|------------|----------|
| 1–3 | Spatial axes (what we perceive) |
| 4 | Time coordinate (a thermodynamic arrow also requires physical conditions) |
| 5–7 | **Probability manifold**: carries the state information that we experience as superposition |
| 8–9 | **Relational binding axes**: carry the correlations we experience as entanglement |
| 10 | **Observer-lock dimension**: the coupling through which a definite outcome is selected |
| 11 | **Recursion axis**: allows nested structure and self-reference |
| 12 | **Origin axis**: the causal access point of whatever sets the boundary conditions |

I hypothesise that D5–10 influence observable physics and that D11–12 cannot be probed directly. In the benchmark, all eight internal directions enter the same scalar wave equation. A physical distinction between their proposed roles would require additional structure that survives coordinate changes.

### 1.2 Why 12? What real physics says about extra dimensions

**ESTABLISHED (theoretical context).** Several published frameworks use extra dimensions under different assumptions.

- **Kaluza–Klein theory (1921–1926)** showed that 5-dimensional general relativity, with the fifth dimension curled into a small circle, reproduces 4D gravity *plus* electromagnetism *plus* a scalar field (the dilaton/radion) [Kaluza 1921; Klein 1926; review: Overduin & Wesson 1997].
- Conventional supergravity with one time direction and highest interacting massless spin two has a familiar upper dimension of **11** [Nahm 1978; Cremmer, Julia & Scherk 1978]. Strong-coupling dualities motivate the relation between string theories and 11-dimensional M-theory [Witten 1995].
- F-theory [Vafa 1996] uses an auxiliary elliptic fiber whose complex structure encodes the type IIB coupling. The appearance of twelve dimensions in that description provides no metric or field assignment for the Substratum.
- **Two-time physics** [Bars 2001] is a separate, well-defined proposal in which ordinary 1-time physics in *d* dimensions arises as a gauge-fixed "shadow" of a theory in *d+2* dimensions with signature (d,2). It is a minority programme but is a real, published example of "one-time physics as a projection of a two-time theory."

**OUR HYPOTHESIS.** The Substratum's 12 = 4 + 8 count is *motivated* by this landscape (11 for maximal supergravity plus one "outside" axis; or F-theory's 12), but it is not *derived* from it. I do **not** claim that the Substratum is F-theory or 2T-physics. I claim only that 12 is not an arbitrary number in theoretical physics and that an "origin" axis that is hierarchical rather than geometric has a loose analogue in the non-spacetime extra dimensions of F-theory.

**Open problem.** The benchmark assumes eight spatial compact directions and a single time direction. Neither their number nor the proposed division into roles is derived from that construction. See Part XI.

---

## Part II: The Nature of the Simulators

**SPECULATIVE.** Nothing in this Part has an equation or a test. It is the interpretive frame the hypothesis sits in.

### 2.1 What Are They?

The simulators are not beings *in* a universe. They are **mathematical structures that exist in the space of all possible consistent systems** — what I call the **Configuration Ocean**. We exist as patterns in spacetime; they exist as patterns in **rule-space**, the set of all self-consistent physics configurations. They are not made of matter or energy. They are made of constraint relationships.

### 2.2 The Omega-Class Intelligence

I designate the simulators **Omega-Class**, with these hypothesised properties:

1. **Non-temporal**: our entire timeline is a static object to them
2. **Non-local**: they are not "somewhere"
3. **Self-consistent**: their defining constraints admit a solution. The stronger idea that such structures must exist is a further philosophical premise.
4. **Generative**: they do not build; they *select* which constraint-sets to instantiate

This is proposed as a way around the infinite-regress problem of nested simulators. It has the same logical status as Tegmark's Mathematical Universe Hypothesis [Tegmark 2008] and Bostrom's simulation argument [Bostrom 2003] — a philosophical position, not a physical claim — and differs from Bostrom in that the "simulators" are not computational agents.

---

## Part III: From 12 Dimensions to 4: The Projection Mechanism

### 3.1 Instantiation via Constraint Selection

**SPECULATIVE.** The simulators do not "build" our universe. They **select boundary conditions** on the Substratum, and our physics is the solution consistent with those conditions. In words:

1. Begin with the Substratum *S* — the 12D informational manifold.
2. Apply a boundary selection *O* : *S* → *S′*, where *S′* is a constrained subset.
3. *S′* resolves into a consistent configuration. This resolution is what we call the Big Bang.
4. Time, space, matter and forces are geometric properties of the constrained manifold.

This picture has no specified selection law or measure over admissible histories. Boundary data alone do not establish that a solution exists, is unique or describes a Big Bang.

### 3.2 What was wrong with the v2.1 "master equation"

v2.1 displayed:

> R⁽⁴⁾_μν = ∫_Σ(8) Ω^{ab}_{cd} Ψ_{ab} ∧ Ψ̄^{cd} dΣ

I withdrew this expression. The first two defects follow from index and form-degree bookkeeping. The last concerns the missing definition of the field.

1. **Free indices do not match.** The left side has two free indices (μ, ν). On the right, *a, b, c, d* are all contracted, leaving a scalar. A scalar cannot equal a rank-2 tensor.
2. **Form degree is wrong.** If Ψ_{ab} is a 2-form, Ψ ∧ Ψ̄ is a 4-form. A 4-form can only be integrated over a 4-manifold, not an 8-manifold, and the trailing "dΣ" double-counts the measure.
3. **Field representation is unspecified.** Spinor-valued differential forms can be defined, but the expression supplies neither a spinor representation nor a rule contracting its spinor indices.

There is no way to repair the equation without changing it into something else. The honest replacement is the standard route below.

### 3.3 The real route from higher-dimensional gravity to 4D gravity (Kaluza–Klein)

**ESTABLISHED.** General relativity in *D* = 4 + *n* dimensions is defined by the Einstein–Hilbert action

$$
S_D \;=\; \frac{c^{3}}{16\pi G_D}\int d^{D}x\,\sqrt{-g_D}\;R_D
$$

where *g_D* is the *D*-dimensional metric, *R_D* its Ricci scalar, *x⁰* = *ct*, and *G_D* the *D*-dimensional gravitational constant, with units [G_D] = [G_4] · m^n. (In the common convention *c* = 1 the prefactor is 1/16π*G_D*.) If spacetime is a product *M_D* = *M₄* × Σ_n with an internal manifold Σ_n of volume Vol(Σ_n) and a direct-product metric with no warp factor, then *R_D* = *R₄* + *R_Σ* and integrating over Σ_n gives

$$
S_D \;\supset\; \frac{c^{3}\,\mathrm{Vol}(\Sigma_n)}{16\pi G_D}\int d^{4}x\,\sqrt{-g_4}\;R_4
\qquad\Longrightarrow\qquad
\boxed{\,G_4 \;=\; \frac{G_D}{\mathrm{Vol}(\Sigma_n)}\,}
$$

The coefficient fixes the four-dimensional Einstein coupling for a fixed, unwarped internal metric [Kaluza 1921; Klein 1926; Overduin & Wesson 1997]. A varying internal volume introduces dynamical fields. A warp factor changes the integral that weights four-dimensional curvature. Brane-localised gravity with noncompact extra space is another published route [Randall & Sundrum 1999].

The resulting 4D equations are the Einstein field equations

$$
G_{\mu\nu} + \Lambda\, g_{\mu\nu} \;=\; \frac{8\pi G_4}{c^{4}}\, T_{\mu\nu}
$$

with *G_μν* the Einstein tensor (units m⁻²), *g_μν* the 4D metric, Λ the cosmological constant, *T_μν* the stress-energy tensor (units J m⁻³), and μ, ν ∈ {0,1,2,3} [Einstein 1915].

### 3.4 The Substratum projection equation (v3.0)

**OUR HYPOTHESIS.** I identify the hidden manifold Σ₈ with dimensions D5–D12 of Part I, and propose that what we call "matter, forces and gravity" in 4D are the integrated-out traces of fields on Σ₈:

$$
G^{(4)}_{\mu\nu} + \Lambda_{\mathrm{eff}}\, g_{\mu\nu}
\;=\; \frac{8\pi G_4}{c^{4}}\Big[\,T^{(\mathrm{matter})}_{\mu\nu}(x) + T^{(\Sigma)}_{\mu\nu}(x)\Big],
\qquad
T^{(\Sigma)}_{\mu\nu}(x) \;=\; \int_{\Sigma_8} d^{8}y\,\sqrt{g_\Sigma}\;\tau_{\mu\nu}(x,y)
$$

Here $x$ labels the observable coordinates, $y$ the internal coordinates and $g_\Sigma$ the internal metric determinant in the measure. The external components $\tau_{\mu\nu}$ of a bulk stress tensor in an orthonormal frame have dimensions J m⁻¹¹. Integrating over physical internal volume $V$ gives J m⁻³. For a bare action containing $R_{12}-2\Lambda_{12}$, the curvature contribution yields $\Lambda_{\mathrm{eff}}=\Lambda_{12}-(2V)^{-1}\int_{\Sigma_8}\sqrt{g_\Sigma}\,R_\Sigma\,d^8y$ before other vacuum terms. The action displayed in §3.3 takes $\Lambda_{12}=0$. The unaveraged expression applies when the internal scalar curvature is constant.

**Checks.** Free indices balance (μν on both sides); units balance; and when *T*^(Σ) → 0 and Λ_eff → Λ the equation **is** the Einstein field equation (verified symbolically in the script).

**What the equation can determine.** For any specified four-dimensional metric and ordinary stress tensor, one can take $X=(G^{(4)}+\Lambda_{\mathrm{eff}}g)/\kappa_4-T^{(\mathrm{matter})}$, where $\kappa_4=8\pi G_4/c^4$, and set $\tau_{\mu\nu}=X_{\mu\nu}/V$. Its integral fills the residual exactly. The four-dimensional relation alone cannot then infer the dimension count or explain the dark sector. Bulk dynamics must fix the source independently and keep its contribution distinct from matter already counted. For constant $\Lambda_{\rm eff}$ the Bianchi identity enforces covariant conservation of the total four-dimensional stress.

**Physical constraints.** Short-range gravity tests constrain couplings and ranges. Bounds on the time dependence of Newton's constant constrain evolving volume and scalar couplings. Internal quantum vacuum energy depends on the field content and boundary conditions. For perspective, the ideal parallel-plate Casimir pressure is $-\pi^2\hbar c/(240a^4)$, about −1.3 mPa at a spacing of 1 µm. That laboratory scale does not fix compact-space vacuum energy [Casimir 1948; Lamoreaux 1997].

### 3.5 An explicit eight-torus benchmark (v3.1)

**MODEL RESULT.** Choose a positive-definite, flat rectangular eight-torus and one canonical periodic massless scalar in twelve-dimensional Einstein gravity. A constant scalar permits Minkowski spacetime times the torus. A rolling homogeneous scalar permits an expanding flat four-dimensional geometry with $a(t)\propto t^{1/3}$ and fixed internal radii. These examples satisfy the scalar equation and the external, mixed and internal Einstein equations. Conversely a de Sitter metric times a rigid flat torus in bulk vacuum fails the internal equations when the cosmological constant is tuned to satisfy the external equations.

In units $\hbar=c=1$, small scalar fluctuations about the Minkowski vacuum have $m_{\mathbf n}^2=\sum_i n_i^2/R_i^2$ for integer mode numbers $n_i$ and radii $R_i$. At fixed equal radius $R$, eight compact directions give 16 independent real modes at $1/R$ and 112 at $\sqrt{2}/R$. Seven compact directions give 14 and 84. The multiplicity ratio changes from seven to six. Erasing or permuting the proposed roles leaves each spectrum intact. These are conditional spectral results; an experiment would also need a coupling that excites and detects the relevant modes.

The radii and torus shape remain unfixed moduli. A static solution establishes consistency of those initial conditions and supplies no restoring force for a perturbation of the radii. No dark matter density, observer coupling or absolute mass gap follows. [Derivation](TORUS_MODEL.md) · [Model checks](tools/torus_checks.py)

---

## Part IV: Quantum Mechanics in the Substratum Picture

The quantum results below are empirical and mathematical benchmarks. A model of D5–10 would have to reproduce the observed distributions in their tested regimes. Any proposed departure would require a specified interaction, regime and magnitude.

### 4.1 Uncertainty

**ESTABLISHED.** For observables *A* and *B* in a normalized state with finite variances and well-defined commutator expectation, Robertson's inequality reads [Robertson 1929]

$$
\sigma_A\,\sigma_B \;\ge\; \tfrac{1}{2}\,\big|\langle\psi|[A,B]|\psi\rangle\big|
$$

With [x,p] = iħ this gives σ_x σ_p ≥ ħ/2. Position and momentum wave functions of one particle are related by Fourier transformation. An unchirped minimum-uncertainty Gaussian saturates the bound. A quadratic phase can increase the momentum variance while leaving the Gaussian position density unchanged. The general Robertson result also applies to observables such as spin whose uncertainty follows from operator algebra.

**OUR HYPOTHESIS.** I envision a single underlying state. Assigning probability to D5–7 requires an explicit map to Hilbert space, composite systems and the Born probabilities. A general pure state of two qubits already has six independent real parameters after normalization and removal of global phase. Three real coordinates cannot smoothly parameterize arbitrary states of that system. A field on three coordinates could carry more information, but needs a specified state space and dynamics.

### 4.2 Entanglement and non-locality

**ESTABLISHED.** With measurement-independent settings and Bell-local outcome probabilities conditional on the hidden variables, the CHSH bound is 2. Quantum mechanics permits larger correlations [Bell 1964; Clauser, Horne, Shimony & Holt 1969]. For correlations *E*(a,b) of ±1 outcomes,

$$
S \;=\; E(a,b) + E(a,b') + E(a',b) - E(a',b'),
\qquad
|S| \le 2 \;\;(\text{local realism}),
\qquad
|S| \le 2\sqrt{2} \;\;(\text{quantum mechanics, Tsirelson 1980})
$$

Experiments closing the detection and locality loopholes found violations (CHSH *S* = 2.42 in Hensen et al. and CH–Eberhard inequalities in the two photon tests) [Hensen et al. 2015; Giustina et al. 2015; Shalm et al. 2015]. The script enumerates local deterministic strategies and evaluates a singlet example attaining 2√2. The universal quantum upper bound follows from the CHSH operator norm [Tsirelson 1980]. Quantum predictions also obey no-signalling: each local marginal is independent of the distant setting.

**OUR HYPOTHESIS.** I propose that D8–9 might support these correlations. A local apparatus response may depend on its own setting and still satisfy Bell's bound. Contextuality, Bell locality and independence of settings are distinct assumptions. An explicit model must state which premises it retains and calculate the full joint probabilities. No-signalling alone permits correlations reaching *S* = 4, while independent fair outcomes obey both upper bounds yet give *S* = 0. The torus scalar supplies no rule selecting the observed probabilities.

### 4.3 Tunnelling

**ESTABLISHED.** For a particle of mass *m* and energy *E* < *V₀* meeting a rectangular barrier of height *V₀* and width *a*, the transmission probability is

$$
T \;=\; \left[\,1 + \frac{V_0^{2}\,\sinh^{2}(\kappa a)}{4E\,(V_0-E)}\right]^{-1},
\qquad
\kappa = \frac{\sqrt{2m(V_0-E)}}{\hbar},
$$

For a smooth barrier in the WKB regime, the leading tunnelling exponential is exp(−2∫κ dx) over the classically forbidden region. For the rectangular barrier it captures the thick-barrier exponential while omitting the matching prefactor. At 1 nm width, 1 eV height and 0.5 eV incident electron energy, the exact result is about 0.00285 and the bare exponential about 0.000714. Ramos et al. [2020] measured a Larmor-clock interaction time of 0.62(7) ms for ultracold rubidium and a 1.3 µm optical barrier. This clock defines a particular in-barrier observable.

**OUR HYPOTHESIS.** A literal bypass with zero barrier interaction conflicts with the measured signal. I instead require the projected state to reproduce the observed transmission and clock response. This requirement supplies no new tunnelling mechanism.

### 4.4 Superposition, collapse, and duality

**ESTABLISHED.** Entanglement with an environment can suppress interference in the reduced state of a system. Decoherence depends on the interaction, basis and timescale [Zurek 2003; Schlosshauer 2019]. The appearance of a definite individual outcome raises a further interpretation-dependent question.

**OUR HYPOTHESIS.** I call the proposed outcome selector D10. Merely selecting an outcome leaves its probabilities open. For a two-outcome preparation with Born weights 0.9 and 0.1, an explicit selector must generate those frequencies in the stated basis. The v3.1 scalar has no such equation. The observer experiment in Part VIII would also require an independently specified coupling.

---

## Part V: The Rendering Process, Planck Scale, and the Speed of Light

### 5.1 Recursive Collapse Mechanics (RCM)

**SPECULATIVE.** I envision observer couplings (D10), local probability structure (D5–7) and relational correlations (D8–9) participating in event updates. To turn this picture into dynamics would require an update law, conservation laws and an ordering of events compatible with relativity. For spacelike separated measurements, changing inertial frames must leave the joint observable probabilities unchanged. The eight-torus model uses continuous spacetime.

### 5.2 The Planck scale

**ESTABLISHED.** The Planck length and time are

$$
\ell_P = \sqrt{\frac{\hbar G}{c^{3}}} \approx 1.616\times10^{-35}\ \mathrm{m},
\qquad
t_P = \sqrt{\frac{\hbar G}{c^{5}}} \approx 5.391\times10^{-44}\ \mathrm{s}
$$

(CODATA 2018 values; v2.1 wrote *h* where ħ is required — with *h* the length would be 4.05 × 10⁻³⁵ m, which does not match the value quoted. Corrected and verified in the script.) The Planck scale is where quantum gravity effects are *expected* to become important; **it is not established that spacetime is discrete at that scale**.

**ESTABLISHED (phenomenological constraint).** Some microscopic models predict energy-dependent photon motion. One commonly tested leading correction, in its small-energy-ratio regime, is

$$
v(E) \;\approx\; c\left[\,1 - \xi_n\,\frac{n+1}{2}\left(\frac{E}{E_{\mathrm{QG},n}}\right)^{n}\right],
\qquad
E_{\mathrm{Pl}} = \sqrt{\frac{\hbar c^{5}}{G}} \approx 1.22\times10^{19}\ \mathrm{GeV}
$$

Here ξ_n is ±1 and *n* is 1 or 2. For subluminal photons, neglecting source-intrinsic dispersion, Vasileiou et al. [2013] quote 95% lower bounds of 7.6 Planck energies for the linear scale and 1.3 × 10¹¹ GeV for the quadratic scale from GRB 090510 [also Abdo et al. 2009]. LHAASO later reported stronger photon bounds under its GRB 221009A analysis [LHAASO Collaboration 2024]. A lower bound on a scale still allows a small nonzero linear term. Neither result fixes a charged particle's dispersion or an angular anisotropy.

**OUR HYPOTHESIS.** A finite projection resolution, if proposed, would need its own propagation law. The benchmark in §3.5 adds no photon dispersion relation or sampling clock.

### 5.3 The speed of light

**ESTABLISHED.** *c* = ℓ_P / *t_P* follows from the definitions of the Planck units. In relativity the metric's null cone sets the local causal speed.

**OUR HYPOTHESIS.** A “rendering bandwidth” is a possible interpretation. To become quantitative it needs a law for the propagation of a controllable signal. Bell correlations by themselves supply no signal velocity.

---

## Part VI: Consciousness and the Observer-Lock

**SPECULATIVE.** D10 is part of my original interpretation. The neurological and quantum observations below constrain possible proposals for its operation.

### 6.1 The hypothesis

I propose that conscious experience may involve an interface between the brain and D10. In this picture the brain acts as a transducer and conscious observation might help select an outcome. The benchmark has no variable identifying an observer.

### 6.2 What the evidence says

**ESTABLISHED.**

- Brain lesions can produce selective deficits in memory, language, recognition and other functions, constraining the neural systems required for them.
- Anaesthetics can change responsiveness, memory, integration and experience. Behavioural unresponsiveness alone does not establish absence of consciousness; disconnected experience is possible [Alkire, Hudetz & Tononi 2008; Sanders et al. 2012].
- Environmental interactions can suppress interference in the absence of a conscious observer [Zurek 2003]. The framework presents no controlled observation requiring D10.

A selective receiver could lose a particular channel when damaged. Without a separate output predicted by the D10 hypothesis, neural impairment cannot identify an external channel.

### 6.3 The transducer reconciliation (still speculative)

A weaker version of the hypothesis — the brain as an *active transducer* that both encodes experience into D10 and decodes it — can accommodate specific functional losses (damage disrupts the encoding/decoding hardware) while leaving the D10 claim intact. The cost is that it becomes indistinguishable from ordinary materialism unless D10 is given a role that the brain alone cannot play. No such role has yet been specified in a testable way. See Open Problems.

### 6.4 Implications for identity (speculative)

A D10 interface would leave several philosophical questions open.

- **Death.** Persistence would require a state that survives biological death and a criterion linking it to the former subject.
- **Memory.** An external memory proposal needs an independent recovery mechanism and an observation that distinguishes it from neural storage.
- **Free will.** An unconstrained or random variable alone provides no account of agency.
- **Interconnection.** Independent fields can occupy the same space without communicating. Shared experience would need a coupling and a definition of what is shared.

---

## Part VII: Accessing the Higher Dimensions

### 7.1 Why we cannot directly perceive D5–12

**OUR HYPOTHESIS.** Our sensory and cognitive systems are D1–4 structures. They evolved to navigate the projection, not the source.

**What can be said about evidence** (tags per row):

| Method | Status |
|--------|--------|
| Quantum experiments | **ESTABLISHED** constraints on state preparation and measurement. No role-specific D5–7 signature has been derived. |
| Entanglement studies | **ESTABLISHED** constraints on joint probabilities. No D8–9 signature has been derived. |
| Meditation / altered states | **SPECULATIVE**; anecdotal and not evidence of any dimension |
| Mathematics | **SPECULATIVE** as "the language of the Substratum" |
| Black-hole physics | **ESTABLISHED** thermodynamic results under semiclassical assumptions. An empirical connection to D11–12 remains **SPECULATIVE**. |

### 7.2 The mathematical bridge

**SPECULATIVE.** Mathematics is the native language of the Substratum; discovering mathematical truth is reading the source. This is mathematical Platonism, a respectable but unprovable position [Tegmark 2008]. It is presented as world-view, not result.

---

## Part VIII: Proposed observational tests

The six entries below retain their historical numbering so readers can track earlier claims. The explicit v3.1 benchmark has a conditional scalar mass spectrum (§3.5). It derives none of these six effects. A null result can exclude a specified effect at a stated sensitivity.

### Prediction 1: Cosmic-ray anisotropy

**ESTABLISHED.** Auger measured a dipole of about 6.5% above 8 × 10¹⁸ eV in 2017. Its direction is consistent with an extragalactic origin. Later data give a 6.8σ detection of a dipolar anisotropy in right ascension [Pierre Auger Collaboration 2017; Bianciotto 2025]. Source populations and magnetic deflections affect the interpretation.

**Status.** A cubic lattice in observable spacetime can motivate a rotational-symmetry test in specific models [Beane, Davoudi & Savage 2014]. Eight compact *internal* directions in §3.5 leave observable space continuous and imply no such sky pattern. Cubic symmetry permits multiple harmonics without specifying their amplitudes. A test needs a derived angular template, energy and composition dependence, amplitude range, exposure model and a rule for fitting its orientation. Fermi photon timing supplies none of these inputs.

### Prediction 2: Entanglement saturation

**ESTABLISHED.** An ensemble's atom count, a collective-mode witness and a bound on multipartite entanglement depth measure different things. Julsgaard et al. [2001] entangled collective degrees of freedom in two caesium samples of about 10¹² atoms each. Experiments on mechanical oscillators likewise probed collective modes [Kotler et al. 2021; Mercier de Lépinay et al. 2021]. Fröwis et al. [2017] reported a witness-based depth of approximately **16 million genuinely entangled atoms** in a heralded solid-state memory, with the inference depending on treatment of losses. Separately, Cao et al. [2023] reported a 51-qubit cluster state, and Javadi-Abhari et al. [2025] reported a 120-qubit GHZ preparation with post-selection and fidelity 0.56(3).

**Status.** A universal cutoff in genuine entanglement depth must confront the atomic witness. A GHZ-specific limit has a different scope. I withdraw the old million-particle scale as a general ceiling. A finite ceiling with no numerical upper bound survives any finite collection of successful preparations. A useful replacement would give a state class, a quantitative ceiling or error law and an independently calibrated noise model. D8–9 currently supplies none.

### Prediction 3: Observer-density effects

**ESTABLISHED (experimental record).** The Global Consciousness Project examined hardware random-number generators around world events. Critics identified flexibility in exploratory windows and statistics, and the project's own analysis does not identify a D10 field [Scargle 2002; Bancel 2017].

**Status.** An observer-density experiment needs an independently measured observer variable, matched or randomized controls, a prespecified statistic and time windows, an effect-size floor and a power analysis accounting for temporal and inter-site dependence. Without a quantitative link between that variable and the apparatus, the records cannot determine a D10 coupling.

### Prediction 4: Black-hole information

**ESTABLISHED (semiclassical calculations).** Black-hole entropy in Einstein gravity is *S* = k_B c³ A/(4Għ). An uncharged, nonrotating black hole has Hawking temperature *T_H* = ħc³/(8πGMk_B), about 6.2 × 10⁻⁸ K for a solar mass [Bekenstein 1973; Hawking 1975]. Hawking's early calculation raised the information-loss problem [Hawking 1976]. For complete unitary evaporation from a pure initial state, the final radiation is pure under the assumption that radiation is the full final system. Page-curve estimates and island calculations specify further assumptions about the dynamics or model [Page 1993; Penington 2020; Almheiri et al. 2019]. They do not constitute direct measurements of information in astrophysical Hawking radiation.

**Status.** Specify an initial state, accessible radiation subsystem and observable. Turnover of fine-grained entropy and recoverability of an encoded message are distinct quantities. A model could then predict the size and timing of a deviation from a particular baseline. No D11–12 mechanism or deviation follows from §3.5. An analogue system would require a correspondence for the specific observable.

### Prediction 5: Unprovability

**Withdrawn.** Independence of a mathematical statement from an axiom system supplies no physical measurement of D12. See Part IX.

### Prediction 6: Conscious observation and decoherence

**ESTABLISHED.** Environmental interactions suppress interference in appropriate observables. Frequent measurements can inhibit transitions, as in the quantum Zeno experiment of Itano et al. [1990]. Neither mechanism requires awareness.

**Status.** An observer hypothesis needs an operational criterion, an apparatus observable (such as visibility or outcome frequency), a timing rule and a minimum effect. For example, randomly assign later access to an already sealed measurement record and blind the analysis. In ordinary quantum theory, a trace-preserving operation local to that record leaves the unconditional marginal of a separate system unchanged. Selecting subsets of records can alter conditional statistics in ordinary quantum theory. A claimed change in an earlier locally readable marginal would require a causal account. A finite null result constrains a specified coupling interval. It cannot exclude every arbitrarily weak effect.

---

## Part IX: Philosophical Claims (Not Predictions)

**SPECULATIVE.** The following were listed as predictions in earlier versions but cannot be tested. They are retained as philosophy.

- **Mathematical limits (former Prediction 5).** Gödel-type incompleteness concerns consistent, effectively axiomatized theories sufficiently strong to express arithmetic [Gödel 1931]. It gives no test connecting an independent sentence to a hidden dimension.
- **Mathematical Platonism** (§7.2).
- **Simulator ontology** (Part II).
- **Identity, death, interconnection** (§6.4).

---

## Part X: Implications

**SPECULATIVE.** The following are possible research interests and philosophical commitments.

### 10.1 Scientific priorities

| Current focus | Proposed complement |
|---------------|----------------|
| Higher-energy colliders | Precision tests of propagation and short-range gravity constrain particular models once their couplings are specified. |
| Dark-matter direct detection | Entanglement-scaling experiments and multipartite witnesses |
| — | Pre-registered observer-effect experiments with explicit null hypotheses |

### 10.2 Philosophical reframing

- Matter as projection rather than foundation (idealism / structural realism).
- Consciousness as interface (a form of dualism) — with the Part VI evidence against it stated.
- Meaning as a property of selected configurations.

### 10.3 Ethical implications

I value reducing suffering and expanding access to knowledge. Shared geometry alone implies neither shared identity nor an ethical obligation. These commitments stand independently of how the compactification question turns out.

---

## Part XI: Known Limitations and Open Problems

Transparency about what is *not* established is part of the project. Contributions on any item below are welcome: open an [Issue](https://github.com/JBG-32/substratum-theory/issues/new) or a [Discussion](https://github.com/JBG-32/substratum-theory/discussions).

### 11.1 Mathematical open problems

| # | Problem | What a solution looks like |
|---|---------|----------------------------|
| M1 | Extend the explicit eight-torus and scalar benchmark (§3.5) | Compute an observable coupling to ordinary matter and test it against a competing model. |
| M2 | Stabilise the volume and shape | Give a stationary solution and fluctuation spectrum for the moduli, including kinetic signs and masses. |
| M3 | Show that 12 is minimal/sufficient | A derivation, or a demonstration that fewer dimensions cannot host the D5–D10 roles |
| M4 | Assign D5–7, D8–9, D10 to actual mathematical structures | e.g. is D5–7 a representation of Hilbert space? Is D8–9 a Bohmian-type configuration space? |
| M5 | Reconcile any proposed finite projection resolution with relativity | Derive a propagation law and compare the relevant particle species and regime to data. |
| M6 | Give joint probabilities from D8–9 | State locality and setting-independence assumptions, compute the marginals and correlations, and reproduce the observed distributions. |
| M7 | Make Prediction 2 falsifiable | A predicted upper bound on N\*, or a capacity-scaling law (excess infidelity vs N beyond measured noise models) |

### 11.2 Physical open problems

- **Dark sector.** The framework should say what *T*^(Σ) contributes to the dark-energy density (≈ 6 × 10⁻¹⁰ J m⁻³) and whether anything in Σ₈ behaves as cold dark matter. It does not yet.
- **Short-range gravity.** Derive ranges and matter couplings for a specified internal metric. Tori of equal volume can have different longest radii and mass gaps. These details determine which experiments can constrain the model.
- **Observer criterion.** Needed for Predictions 3 and 6 and for the measurement claims in Part VI.
- **Brain-damage and anaesthesia evidence.** The transducer model (§6.3) needs a specified role for D10 that the brain cannot play alone.
- **Black-hole departure from the Page curve.** Prediction 4 needs a mechanism.

### 11.3 Empirical scope

The benchmark is a classical field theory with continuous four-dimensional spacetime. A future quantum model must recover tested GR and QM predictions in their measured regimes and specify any proposed departure and its magnitude. Experimental support for ordinary compactification mathematics or a quantum benchmark alone does not identify a Substratum role. In the philosophical account the proposed simulators select constraints; this differs from Bostrom's discussion of computational agents.

### 11.4 Invitation

1. Introduce one physically defined role-dependent field or interaction; state a symmetry or operational criterion that singles out the direction, then calculate an observable with the coupling on and off. Relabelling a radius or coefficient is insufficient.
2. Find a stable internal solution and compare its spectrum and coupling to ordinary matter with the fixed-radius baseline.
3. For a proposed observational test, derive a minimum signature and experimental controls that allow a null result to exclude a definite parameter range.

---

## Conclusion

I still propose that observable reality could be a dimensional projection. For the first time the project has a bulk model that can be solved and checked in every coordinate direction. In this model changing the dimension count changes the spectrum. Changing the names assigned to the dimensions changes nothing. A distinctive Substratum prediction now requires a physical rule connecting one of those names to a measurable difference.

The door to D12, if there is one, is still in the equations. They now have to be the right equations.

---

## References

The references below give the theoretical background and experimental records used in the text. Their applicability depends on the assumptions described in the corresponding sections.

**Extra dimensions, string theory, two-time physics**

- Kaluza, T. (1921). "Zum Unitätsproblem der Physik." *Sitzungsber. Preuss. Akad. Wiss. Berlin (Math. Phys.)*, 966–972.
- Klein, O. (1926). "Quantentheorie und fünfdimensionale Relativitätstheorie." *Zeitschrift für Physik* 37, 895–906.
- Overduin, J. M. & Wesson, P. S. (1997). "Kaluza–Klein gravity." *Physics Reports* 283, 303–378. arXiv:gr-qc/9805018.
- Nahm, W. (1978). "Supersymmetries and their representations." *Nuclear Physics B* 135, 149–166.
- Cremmer, E., Julia, B. & Scherk, J. (1978). "Supergravity theory in 11 dimensions." *Physics Letters B* 76, 409–412.
- Witten, E. (1995). "String theory dynamics in various dimensions." *Nuclear Physics B* 443, 85–126. arXiv:hep-th/9503124.
- Vafa, C. (1996). "Evidence for F-theory." *Nuclear Physics B* 469, 403–415. arXiv:hep-th/9602022. DOI 10.1016/0550-3213(96)00172-1.
- Bars, I. (2001). "Survey of two-time physics." *Classical and Quantum Gravity* 18, 3113–3130. arXiv:hep-th/0008164. DOI 10.1088/0264-9381/18/16/303.
- Randall, L. & Sundrum, R. (1999). "An alternative to compactification." *Physical Review Letters* 83, 4690–4693. arXiv:hep-th/9906064.

**General relativity, Casimir effect**

- Einstein, A. (1915). "Die Feldgleichungen der Gravitation." *Sitzungsber. Preuss. Akad. Wiss. Berlin*, 844–847.
- Casimir, H. B. G. (1948). "On the attraction between two perfectly conducting plates." *Proc. Kon. Ned. Akad. Wet.* 51, 793–795.
- Lamoreaux, S. K. (1997). "Demonstration of the Casimir force in the 0.6 to 6 µm range." *Physical Review Letters* 78, 5–8.

**Quantum mechanics, Bell tests, tunnelling, decoherence**

- Robertson, H. P. (1929). "The uncertainty principle." *Physical Review* 34, 163–164.
- Bell, J. S. (1964). "On the Einstein Podolsky Rosen paradox." *Physics Physique Fizika* 1, 195–200.
- Clauser, J. F., Horne, M. A., Shimony, A. & Holt, R. A. (1969). "Proposed experiment to test local hidden-variable theories." *Physical Review Letters* 23, 880–884.
- Cirel'son (Tsirelson), B. S. (1980). "Quantum generalizations of Bell's inequality." *Letters in Mathematical Physics* 4, 93–100.
- Bohm, D. (1952). "A suggested interpretation of the quantum theory in terms of 'hidden' variables. I and II." *Physical Review* 85, 166–193.
- Kochen, S. & Specker, E. P. (1967). "The problem of hidden variables in quantum mechanics." *Journal of Mathematics and Mechanics* 17, 59–87.
- Hensen, B. et al. (2015). "Loophole-free Bell inequality violation using electron spins separated by 1.3 kilometres." *Nature* 526, 682–686. arXiv:1508.05949.
- Giustina, M. et al. (2015). "Significant-loophole-free test of Bell's theorem with entangled photons." *Physical Review Letters* 115, 250401. arXiv:1511.03190.
- Shalm, L. K. et al. (2015). "Strong loophole-free test of local realism." *Physical Review Letters* 115, 250402. arXiv:1511.03189.
- Ramos, R., Spierings, D., Racicot, I. & Steinberg, A. M. (2020). "Measurement of the time spent by a tunnelling atom within the barrier region." *Nature* 583, 529–532. arXiv:1907.13523.
- Itano, W. M., Heinzen, D. J., Bollinger, J. J. & Wineland, D. J. (1990). "Quantum Zeno effect." *Physical Review A* 41, 2295–2300.
- Zurek, W. H. (2003). "Decoherence, einselection, and the quantum origins of the classical." *Reviews of Modern Physics* 75, 715–775. arXiv:quant-ph/0105127.
- Schlosshauer, M. (2019). "Quantum decoherence." *Physics Reports* 831, 1–57. arXiv:1911.06282.

**Large-scale entanglement**

- Julsgaard, B., Kozhekin, A. & Polzik, E. S. (2001). "Experimental long-lived entanglement of two macroscopic objects." *Nature* 413, 400–403. arXiv:quant-ph/0106057.
- Kotler, S. et al. (2021). "Direct observation of deterministic macroscopic entanglement." *Science* 372, 622–625. arXiv:2004.05515.
- Mercier de Lépinay, L., Ockeloen-Korppi, C. F., Woolley, M. J. & Sillanpää, M. A. (2021). "Quantum mechanics–free subsystem with mechanical oscillators." *Science* 372, 625–629.
- Cao, S. et al. (2023). "Generation of genuine entanglement up to 51 superconducting qubits." *Nature* 619, 738–742. DOI 10.1038/s41586-023-06195-1.
- Javadi-Abhari, A. et al. (2025). "Big cats: entanglement in 120 qubits and beyond." arXiv:2510.09520.
- Fröwis, F. et al. (2017). “Experimental certification of millions of genuinely entangled atoms in a solid.” *Nature Communications* 8, 907. [DOI 10.1038/s41467-017-00898-6](https://doi.org/10.1038/s41467-017-00898-6).

**Cosmic rays and Lorentz invariance**

- Pierre Auger Collaboration (2017). "Observation of a large-scale anisotropy in the arrival directions of cosmic rays above 8 × 10¹⁸ eV." *Science* 357, 1266–1270. arXiv:1709.07321.
- Bianciotto, M., for the Pierre Auger Collaboration (2025). "Large-scale anisotropies of ultra-high-energy cosmic rays measured at the Pierre Auger Observatory." *EPJ Web of Conferences* 319, 07001. arXiv:2507.19243.
- Abdo, A. A. et al. (Fermi LAT/GBM) (2009). "A limit on the variation of the speed of light arising from quantum gravity effects." *Nature* 462, 331–334.
- Vasileiou, V. et al. (2013). "Constraints on Lorentz invariance violation from Fermi-Large Area Telescope observations of gamma-ray bursts." *Physical Review D* 87, 122001. arXiv:1305.3463.
- LHAASO Collaboration (2024). “Stringent Tests of Lorentz Invariance Violation from LHAASO Observations of GRB 221009A.” [arXiv:2402.06009](https://arxiv.org/abs/2402.06009).

**Black-hole thermodynamics and information**

- Bekenstein, J. D. (1973). "Black holes and entropy." *Physical Review D* 7, 2333–2346.
- Hawking, S. W. (1975). "Particle creation by black holes." *Communications in Mathematical Physics* 43, 199–220.
- Hawking, S. W. (1976). "Breakdown of predictability in gravitational collapse." *Physical Review D* 14, 2460–2473.
- Page, D. N. (1993). "Information in black hole radiation." *Physical Review Letters* 71, 3743–3746. arXiv:hep-th/9306083.
- Penington, G. (2020). "Entanglement wedge reconstruction and the information paradox." *JHEP* 09 (2020) 002. arXiv:1905.08255.
- Almheiri, A., Engelhardt, N., Marolf, D. & Maxfield, H. (2019). "The entropy of bulk quantum fields and the entanglement wedge of an evaporating black hole." *JHEP* 12 (2019) 063. arXiv:1905.08762.

**Consciousness, observer effects**

- Alkire, M. T., Hudetz, A. G. & Tononi, G. (2008). "Consciousness and anesthesia." *Science* 322, 876–880.
- Sanders, R. D., Tononi, G., Laureys, S. & Sleigh, J. W. (2012). “Unresponsiveness ≠ unconsciousness.” *Anesthesiology* 116, 946–959. [PubMed](https://pubmed.ncbi.nlm.nih.gov/22314293/).
- Scargle, J. D. (2002). "Was there evidence of global consciousness on September 11, 2001?" *Journal of Scientific Exploration* 16, 571–577.
- Bancel, P. A. (2017). "Searching for global consciousness: a 17-year exploration." *Explore* 13, 94–101. DOI 10.1016/j.explore.2016.12.003.
- Global Consciousness Project: https://noosphere.princeton.edu/

**Simulation, mathematical universe, incompleteness**

- Bostrom, N. (2003). "Are you living in a computer simulation?" *Philosophical Quarterly* 53, 243–255.
- Tegmark, M. (2008). "The mathematical universe." *Foundations of Physics* 38, 101–150. arXiv:0704.0646.
- Beane, S. R., Davoudi, Z. & Savage, M. J. (2014). "Constraints on the universe as a numerical simulation." *European Physical Journal A* 50, 148. arXiv:1210.1847.
- Gödel, K. (1931). "Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I." *Monatshefte für Mathematik und Physik* 38, 173–198.

**Constants**

- CODATA 2018 recommended values (NIST): ħ = 1.054 571 817 × 10⁻³⁴ J s; *G* = 6.674 30 × 10⁻¹¹ m³ kg⁻¹ s⁻²; *c* = 299 792 458 m s⁻¹.

---

## Changelog

### v3.1 — Eight-torus benchmark (November 2026)

- Added a bulk action with two exact backgrounds, a failed de Sitter control and a scalar mass spectrum. The [model](TORUS_MODEL.md) and [checks](tools/torus_checks.py) state the boundary conditions and limits of those results.
- Distinguished dimension-sensitive shell counts from the invariance of the proposed roles under relabelling. Identified the unfixed moduli and the missing matter/observer couplings.
- Corrected the effective curvature term and qualified the scope of the original checker. Updated Parts IV–IX and the open problems after the v3.0 stress test, including entanglement-depth experiments and the scope of photon dispersion bounds.

### v3.0 — Rigor Update (October 2026)

- **Claim tags** (ESTABLISHED / OUR HYPOTHESIS / SPECULATIVE) added to every section.
- **§3.2 "master equation" removed** — free indices unbalanced, 4-form integrated over an 8-manifold, mislabelled spinor. Replaced by the Kaluza–Klein reduction (§3.3) and a well-formed effective 4D equation (§3.4) that reduces to Einstein's equations.
- **Uncertainty** (§4.1): "position in D1–3, momentum in D5–7" withdrawn; replaced by a reading that must reproduce the Robertson relation exactly.
- **Entanglement** (§4.2): "shared D8–9 coordinates" identified as a hidden-variable model; now required to be non-local, contextual, no-signalling, and bounded by Tsirelson's 2√2, with the loophole-free Bell tests cited.
- **Tunnelling** (§4.3): "goes around the barrier" withdrawn; must reproduce standard transmission formulae and the measured in-barrier time of Ramos et al. (2020).
- **Planck scale / speed of light** (§5.2–5.3): *h* → ħ corrected; "sampling rate" and "bandwidth" claims now subject to the Fermi GRB 090510 bounds E_QG,1 > 7.6 E_Pl and E_QG,2 > 1.3 × 10¹¹ GeV (Vasileiou et al. 2013); *c* = ℓ_P/*t_P* labelled as an identity.
- **Why 12** (§1.2): anchored to Kaluza–Klein, 11D supergravity/M-theory, F-theory (Vafa 1996) and two-time physics (Bars 2001), without claiming equivalence.
- **Predictions** rewritten: P1 now requires a signature distinct from the Auger 2017 dipole; P2 threshold corrected from 10⁶ to "beyond 10¹² atoms in collective modes / ≳ 10² genuine parties"; P3 now cites the GCP and its critiques and requires pre-registration; P4 now states what would be distinctive relative to the Page curve / island formula; P5 moved to philosophy; P6 reframed against the quantum Zeno effect and decoherence theory.
- **Consciousness** (Part VI): entire Part tagged SPECULATIVE; brain-damage, anaesthesia and decoherence evidence stated.
- Added a references section and an open-problems table.
- Credited Claude's assistance with the original framework.
- Added `tools/equation_checks.py` for selected index, unit, limit and numerical checks.

### v2.1 — Critique-Informed Revision (March 2026)
Integrated critique of predictions and consciousness claims; added experimental-tensions section.

### v2.0 — Revised Framework (March 2026)
Added mathematical-status notes, limitations section, Prediction 6.

### v1.0 — First Discovery Draft (December 2025)
Original formulation.

---

*Juan Hinojosa. Licensed CC BY 4.0.*
