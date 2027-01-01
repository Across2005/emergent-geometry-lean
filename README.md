# emergent-geometry-lean

Lean formalization code for the paper:

**Dimension, Tensor Factors, and Emergent Geometry: A Deductive Chain of No-Go Constraints and a Conjectural Spacetime-Emergence Program**

Author: Yue Zheng (Civil Aviation University of China, Tianjin, China; ORCID 0009-0001-6730-0935).

This repository contains only the Lean formalization skeleton for the paper above; the manuscript itself is not included.

## Repository layout

- `Emergence.lean` — the Lean skeleton, with every declaration classified (see below).
- `verify/verify_emergence.py` — symbolic checks of Lemmas B and C (peak, monotonicity).
- `verify/verify_microcanonical_dimensionless.py` — dimensionless momentum scale, discrete peak lattice, asymptotics.
- `verify/*.out` — the captured outputs of the two scripts, as deposited.
- `lean-toolchain` — the pinned toolchain (Lean 4.36.0).

Run the verification from the repository root:

    python verify/verify_emergence.py
    python verify/verify_microcanonical_dimensionless.py

## Status disclosure

Every declaration in `Emergence.lean` falls into exactly one of three classes.

**Machine-checked (Lean, exit code 0).** The dimension arithmetic of tensor factors: `dim_cart_add`, `dim_tensor_mul`, `dim_pow`, `tensor_one`, and `clarification : 1^n ≠ n` for `n > 1` (Theorem 1 of the paper).

**Placeholders (not proved).** The analytic lemmas and theorems — Lemma A (phase-space volume), Lemma B (peak), Lemma C (monotonicity), Lemma D0 (bond-dimension lower bound), Proposition 4 (contraction), Theorem 3 (modular time relative to a given dynamics) and Theorem 4 (composite modular flow) — are declared as `placeholder_*` with `True` statements and gap notes. **No continuum claim of the paper is represented here as a machine proof.** Mathlib is not available for this project.

**Cited physical inputs and labelled conjectures (axioms, not proofs).** `tomita_takesaki`, `mps_representation`, `area_law`, `second_law`, `thermal_time_postulate`, `reality_enumeration`, `emergent_metric`, `sacred_timeline` (Conjecture C).

The symbolic checks of the paper are done by the scripts in `verify/`, whose outputs are deposited with them.

## Relation to OpenAI's openai/math releases (checked 2027-01-01)

OpenAI maintains a public collection of mathematical manuscripts and Lean formalizations produced by an unnamed internal model (the `openai/math` repository; families are listed in its `CONTENTS.md`, releases in `history.md`). OpenAI states that these are raw research data rather than polished papers and notes that some unformalized results may contain issues; press coverage of the 26 October 2026 company statement reports that OpenAI is not submitting these results to a journal. In the release log, three manuscripts were withdrawn on 2026-10-07 after a sign error and 14 other manuscripts were revised. Everything quoted below is therefore cited as an unrefereed preprint with its formalization status stated explicitly.

No declaration in this repository is a consequence of those results, and none of them is imported here as a proof.

### Items checked against this repository

- Family 265, "Area laws and tensor networks for two-dimensional gapped systems" (2026-09-24): an area law and a PEPS bond-dimension bound, with, as of 2027-01-01, no Lean formalization listed in OpenAI's `lean/docs` catalogue (no `265.md`), so `axiom area_law` stays class C. It is nonetheless the closest published formal statement to the area law and to the bond-dimension bound used in Lemma D0, and it is cited in the manuscript as a preprint.
- Family 390, "Failure of weak and strong cosmic censorship in vacuum" (2026-12-30, Lean-formalized): the declarations here use the thermal time hypothesis, the area law and the modular structure, and assume neither the hiding of singularities nor global hyperbolicity of the classical geometry; the failure of cosmic censorship therefore does not bear on any declaration in this file. The same family's construction near empty anti-de Sitter data is compatible with the manuscript's open covariance conjecture and is not a counterexample to it.

## Citation and identifier

The paper of this repository is deposited on aiXiv. The links below are the ones aiXiv itself provides for that record.

- Paper page (aiXiv): https://aixiv.online/abs/2701.00014
- PDF of the deposited version: https://aixiv.online/pdf/2701.00014v2
- LaTeX source of the deposited version: https://aixiv.online/src/2701.00014v2
- BibTeX: https://aixiv.online/bibtex/2701.00014
- Deposited version: v2; content hash of the deposited LaTeX source: `sha256:c3168a432b9e8f5c9cf37ef5c10b2130b8f234856f8cb898d24fdc847e4bfbd5`
- Primary category: gr-qc

aiXiv does not expose a DOI field for this record at the time of writing, so the identifier of the deposit is its aiXiv number; the links above are the canonical ones, and the version hash is the immutable evidence of the deposited bytes.

```bibtex
@misc{zheng2027aixiv270100014,
  title         = {Dimension, Tensor Factors, and Emergent Geometry: A Deductive Chain of No-Go Constraints and a Conjectural Spacetime-Emergence Program},
  author        = {Yue Zheng},
  year          = {2027},
  eprint        = {2701.00014},
  archivePrefix = {aiXiv},
  primaryClass  = {gr-qc},
  url           = {https://aixiv.online/abs/2701.00014},
  note          = {aiXiv:2701.00014v2, sha256:c3168a432b9e8f5c…. Code: https://github.com/Across2005/emergent-geometry-lean}
}
```

The repository code and the deposited paper are kept in step: the scripts in `verify/` are the ones quoted in the paper, and the Lean file carries the same three-way classification (machine-checked, explicitly labelled placeholder, cited input).

## Build

Toolchain: Lean 4.36.0 (see `lean-toolchain`). No Mathlib required for the skeleton.

    lean Emergence.lean
