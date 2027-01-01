# emergent-geometry-lean

Lean formalization code for the paper:

**Dimension, Tensor Factors, and Emergent Geometry: A Deductive Chain of No-Go Constraints and a Conjectural Spacetime-Emergence Program**

Author: Yue Zheng (Civil Aviation University of China, Tianjin, China; ORCID 0009-0001-6730-0935).

This repository contains only the Lean formalization skeleton for the paper above; the manuscript itself is not included.

## Status disclosure

A (machine-proved nat skeleton): dimension additivity/multiplicativity, tensor-one, clarification. B (sorry): lemmas A-C, contraction, crossover, Lemma D0 (S <= ln chi implies chi >= e^S; with the area law chi >= e^{cA}). C (axiom): Tomita-Takesaki, composite modular, MPS, area law, second law. D (axiom, labelled conjecture): thermal time, reality enumeration, emergent metric, Conjecture C.

- A class: self-contained Lean-core proofs (nat / definitional skeleton), machine-checked.
- B class: `sorry` placeholders with explicit gap notes; not machine-proved.
- C / D class: `axiom` declarations for cited physical inputs and labelled conjectures; not proofs.

## Relation to OpenAI's openai/math releases (checked 2027-01-01)

OpenAI maintains a public collection of mathematical manuscripts and Lean formalizations produced by an unnamed internal model (the `openai/math` repository; families are listed in its `CONTENTS.md`, releases in `history.md`). OpenAI states that these are raw research data rather than polished papers and notes that some unformalized results may contain issues; press coverage of the 26 October 2026 company statement reports that OpenAI is not submitting these results to a journal. In the release log, three manuscripts were withdrawn on 2026-10-07 after a sign error and 14 other manuscripts were revised. Everything quoted below is therefore cited as an unrefereed preprint with its formalization status stated explicitly.

No declaration in this repository is a consequence of those results, and none of them is imported here as a proof.

### Items checked against this repository

- Family 265, "Area laws and tensor networks for two-dimensional gapped systems" (2026-09-24): an entropy area law for unique ground states of finite-range Hamiltonians plus a PEPS bond-dimension bound. As of 2027-01-01 no Lean formalization for this family is listed in OpenAI's `lean/docs` catalogue (no `265.md`), so `axiom area_law` stays class C. It is nonetheless the closest published formal statement to the area law and to the bond-dimension bound used in Lemma D0, and it is cited in the manuscript as a preprint.
- Family 390, "Failure of weak and strong cosmic censorship in vacuum" (2026-12-30, Lean-formalized): the declarations here use the thermal time hypothesis, the area law and the modular structure, and assume neither the hiding of singularities nor global hyperbolicity of the classical geometry. The failure of cosmic censorship therefore does not bear on any declaration in this file. The same family's construction near empty anti-de Sitter data (an open set admitting smooth future crossing) is compatible with the manuscript's open covariance conjecture and is not a counterexample to it.

## Build

Toolchain: Lean 4.36.0 (see `lean-toolchain`). No Mathlib required for the skeleton.

    lean Emergence.lean

