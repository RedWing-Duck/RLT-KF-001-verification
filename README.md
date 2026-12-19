# RLT-KF-001 verification

Verification copy of RLT-KF-001, the Lean formalization of thesis Chapter 3 (Theorem 3.2, Corollary 3.3) by Dan Hawkley / RLT-FRO, prepared for John Holder's review and publication. Not a fork; the upstream is `thinkthoughts/Bounded-Failure-Window`, branch `rlt-kf-001`. Upstream code and documents keep their licences (MIT for code, CC BY 4.0 for documents; see LICENSE and LICENSE-docs).

| Path | What it is |
|---|---|
| `VERIFICATION.md` | The verification record: hand checks, local Lean build, hash comparison with the VPS run, open items |
| `lean/`, `controls/`, `scripts/run_controls.py` | Unchanged snapshot of the upstream at `fe9c1f0` (see each `SOURCE.md`) |
| `REPORT.md` | Dan's upstream report at `fe9c1f0`, unchanged (see `REPORT.SOURCE.md`) |
| `reproduction/` | Commands run, full build log, step 11–15 outputs, `SHA256SUMS` |
| `reproduction-laptop/` | Third-machine reproduction (Debian laptop, 18 Dec 2026): the full procedure run from the official Mathlib cache, including step 09, with step outputs and logs |
| `LICENSE`, `LICENSE-docs` | This repository's licences (MIT for code, CC BY 4.0 for documents), naming both authors |

Result in one line: Lean 4.37.0 accepts the proofs, `AUDIT PASS: 90 constants, 39 theorems, permitted axioms only`, all five script controls fail for their stated reasons, and steps 12–14 match the VPS hashes byte for byte.

A third run on a separate laptop reproduced the full procedure from the official Mathlib cache, including step 09; see `reproduction-laptop/`.

To rebuild: from `lean/`, `lake exe cache get && lake build`, then follow `reproduction/COMMANDS.md`.
