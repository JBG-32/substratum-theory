# The Substratum Theory

> *A speculative framework proposing that observable 4D reality is a dimensional projection of a 12-dimensional informational manifold.*

**v3.1 · The eight-torus benchmark · November 2026.** A concrete twelve-dimensional model now solves the gravity and matter equations together. It gives a dimension-sensitive scalar spectrum and an explicit test of the roles assigned to the hidden directions.

[Read the model and derivation](TORUS_MODEL.md) · [Read the full theory](THEORY.md) · [View the public site](https://jbg-32.github.io/substratum-theory/)

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Contributions Welcome](https://img.shields.io/badge/contributions-welcome-brightgreen.svg)](CONTRIBUTING.md)

---

## What v3.1 computes

Take eight periodic, equal-radius spatial directions and one massless scalar. Around flat spacetime, the scalar's first two massive levels have the following numbers of independent standing waves.

| Hidden circles | First level | Second level | Multiplicity ratio |
|---|---:|---:|---:|
| Eight | 16 | 112 | 7 |
| Seven | 14 | 84 | 6 |

These are conditional results of standard Kaluza–Klein theory. The geometry fixes them. Erasing the proposed observer label changes neither level. Doubling one circle's radius halves the lowest mass and leaves two modes at that mass. Coupling these modes to an identifiable detector remains an open problem.

The model admits a flat vacuum and an expanding solution in which scalar energy gravitates. The latter satisfies the external, mixed and internal Einstein equations. A deliberately inconsistent de Sitter example passes the external equations and fails the internal ones. The companion calculation shows all three cases. [Derivations, units and reproducibility](TORUS_MODEL.md)

## The wider hypothesis

Juan Hinojosa proposes that four-dimensional spacetime emerges from a twelve-dimensional informational structure. D5–7 are assigned probability, D8–9 entanglement, D10 observer coupling, and D11–12 recursion and origin. These assignments remain conjectural. The model leaves its radii unstabilized and gives no independent reason why nature would select eight extra directions.

The six historical proposals concerning cosmic-ray anisotropy, entanglement depth, observer density, black-hole information, mathematical incompleteness and decoherence are reviewed in Part VIII. None follows from this model. The manuscript identifies what each empirical proposal would need to exclude a specified outcome. [Theory and open problems](THEORY.md)

## Reproduce the checks

~~~sh
python -m pip install numpy sympy
python tools/equation_checks.py
python tools/torus_checks.py
~~~

The first script checks selected equations, numerical examples and a documented failure of the retired v2.1 equation. The second exercises the v3.1 solutions, incorrect source couplings, Fourier spectrum and radius deformation. Both return a nonzero exit status for unexpected failures.

## Contributing and feedback

- **Found a flaw, a wrong citation, or a claim that is not tagged honestly?** [Open an Issue](https://github.com/JBG-32/substratum-theory/issues/new).
- **Want to propose a model for an open problem, argue the philosophy, or ask something?** [Suggest an improvement](https://github.com/JBG-32/substratum-theory/issues/new?template=suggestion.yml) or [ask a question](https://github.com/JBG-32/substratum-theory/issues/new?template=question.yml).

> **How replies work:** an AI assistant reads new feedback and replies first, on behalf of Juan Hinojosa, and says plainly that it is an AI. Anything that asks for Juan's own reply or decision is labelled `needs-juan` and passed to him.
- See [CONTRIBUTING.md](CONTRIBUTING.md) and the [Open Problems](THEORY.md#part-xi-known-limitations-and-open-problems) list in THEORY.md.

The open calculation is to stabilize the torus or introduce a physically defined role-specific interaction and compute what a detector would see. [Contributing guide](CONTRIBUTING.md)

## Status and credits

This is an independently developed, speculative framework. The v3.1 benchmark uses established equations and has not received independent peer review. Juan Hinojosa originated the hypothesis. Earlier versions were developed with assistance from Claude, and the v3.1 derivations, numerical checks and revisions were developed with assistance from OpenAI's Codex. [Contributors](CONTRIBUTORS.md) · [CC BY 4.0](LICENSE)
