# Equality in He's bound for weighted stars in Lin's tree mixture problem

**Authors:** Haobo Ma, Wenlin Zhang

We extend Zixuan He’s answer (3 December 2026, Theorems 2–3 of WRS-P002715, version 1) to Lin’s open question on tree mixtures (arXiv:2612.02091v1, §6.1(4), p. 27) by characterizing equality in the bound for weighted stars. For n ≥ 3 leaves and m ≥ 2n−1 allowed lengths, the observation kernel has dimension binomial(m−n+1,n) exactly when the lengths form an arithmetic progression. We bound the dimension by counting profiles that admit alternative splits of every pair sum. On progressions, an adaptation of Lin’s parity exchange gives a basis.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25566496](https://doi.org/10.5281/zenodo.25566496)
- Concept DOI: [https://doi.org/10.5281/zenodo.25566495](https://doi.org/10.5281/zenodo.25566495)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [lin-2026-weighted-star-mixtures](https://mathesis-omega-research.apps.chrono-ai.fun/papers/lin-2026-weighted-star-mixtures?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Equality in He's bound for weighted stars in Lin's tree mixture problem. Mathesis, version 2. https://doi.org/10.5281/zenodo.25566496

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee4601fbbbdee9b9942514460e812a4bc5b6a07b/D5/S3/Combinatorics/Graph/Steiner/LinWeightedStarConverse.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee4601fbbbdee9b9942514460e812a4bc5b6a07b/D5/S3/Combinatorics/Graph/Steiner/LinWeightedStarConverse.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/ee4601fbbbdee9b9942514460e812a4bc5b6a07b/D5/S3/Combinatorics/Graph/Steiner/LinWeightedStarConverse.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
