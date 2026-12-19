# Third-machine reproduction (Debian laptop, 18 Dec 2026)

A full reproduction of the RLT-KF-001 published procedure on a third machine:
John Holder's Debian 13 laptop (Linux 6.12, x86_64), independent of Dan
Hawkley's VPS and of the container used for the check recorded in
`../VERIFICATION.md`. Run by John's assistant over SSH, 18 Dec 2026, completing about
7:22 PM ET. It stands as another machine verification of the upstream
steps.

## Environment

- Toolchain: Lean 4.37.0 (commit 8ace68f13a4e75a6379035dc8cb6366221ca8c1d),
  installed with elan, as pinned by `lean/lean-toolchain`.
- Source: this repository's `lean/`, `controls/` and `scripts/run_controls.py`,
  byte-identical to upstream `thinkthoughts/Bounded-Failure-Window` at
  `fe9c1f04` (checked by direct file comparison on 18 Dec 2026).
- Comparison reference: `rlt-kf-001/evidence/vps-acceptance/core-summary.json`
  in the upstream repository `thinkthoughts/Bounded-Failure-Window` at commit
  `fe9c1f04d77353424c83ce28f28cf061ddfd6a3f`
  (https://github.com/thinkthoughts/Bounded-Failure-Window/blob/fe9c1f04d77353424c83ce28f28cf061ddfd6a3f/rlt-kf-001/evidence/vps-acceptance/core-summary.json),
  fetched for the run only; it is upstream data and is not part of this
  repository.

## What ran

1. `elan` installed; repository cloned.
2. `lake exe cache get` — SUCCEEDED. Mathlib (b19a33db) and the other
   dependencies came from the official cache. This is step 09 of the
   published procedure, the one step the container run in `../VERIFICATION.md`
   could not reproduce (its network blocked the cache host) and replaced with
   a from-source Mathlib build. No from-source build was needed here.
3. `lake build RltKf001` from the cache: success.
4. Project outputs removed, then steps 11-15 run with `reproduction/steps.py`,
   the same commands and hashing as the published procedure.

Process note, for the record: the first cache attempt (run 1 log) died on a
five-minute git fetch timeout for one dependency (LeanSearchClient). Nothing
was corrupted; the rerun (run 2 log) resumed from the cache step and
completed. Both logs are in this folder.

## Results (steps 11-15, against the VPS reference)

| Step | Result | stdout SHA-256 vs VPS |
|---|---|---|
| 11 lake build RltKf001 | PASS | differs: a6a85649997c715f... (per-module build times, as expected) |
| 12 PrintAxioms | PASS | MATCH 9d23cebc7f86a6cd3494d4887fe5cd89519a83a60707a9cc687de1d9f848505c |
| 13 negative controls | PASS, RESULT PASS | MATCH 29c27532cb3c49c6c3ee2a5d694b732512a517368cc143a055bcf748ea2d63cf |
| 14 leanchecker | PASS | MATCH (empty output) |
| 15 Challenge, ChallengeWrong | PASS | differs: f56e0c22fbb34e3b5... (per-module build times, as expected) |

Step 11 audit line, from `step-outputs/11-lean-build.stdout.txt`:

    AUDIT PASS: 90 constants, 39 theorems, permitted axioms only

All stderr outputs are empty and match. Steps 11 and 15 cannot match the VPS
byte for byte on any machine: lake prints per-module wall-clock times into
them. Their content is as expected.

## Conclusion

The published procedure reproduces end to end on this machine, including the
cache step. Together with Dan's VPS run and the second check in
`../VERIFICATION.md`, the RLT-KF-001 result now stands on three machines.
