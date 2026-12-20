# RLT-KF-001 verification

Verification copy of RLT-KF-001, the Lean formalization of thesis Chapter 3 (Theorem 3.2, Corollary 3.3) by Dan Hawkley / RLT-FRO, prepared for John Holder's review and publication. Not a fork; the upstream is `thinkthoughts/Bounded-Failure-Window`, branch `rlt-kf-001`. Upstream code and documents keep their licences (MIT for code, CC BY 4.0 for documents; see LICENSE and LICENSE-docs).

| Path | What it is |
|---|---|
| `VERIFICATION.md` | The verification record: hand checks, local Lean build, hash comparison with the VPS run, open items |
| `lean/`, `controls/`, `scripts/run_controls.py` | Unchanged snapshot of the upstream at `fe9c1f0` (see each `SOURCE.md`) |
| `REPORT.md` | Dan's upstream report at `fe9c1f0`, unchanged (see `REPORT.SOURCE.md`) |
| `reproduction/` | Commands run, full build log, step 11–15 outputs, `SHA256SUMS` |
| `reproduction-laptop/` | Third-machine reproduction (Debian laptop, 18 Dec 2026): the full procedure run from the official Mathlib cache, including step 09, with step outputs and logs |
| `VERIFICATION-001C.md` | The 001C verification record: counts, independent exact check, laptop reproduction, open items |
| `rlt-kf-001c/` | Unchanged snapshot of the upstream 001C bundle at `0f1edb53` (see each `SOURCE.md`) |
| `REPORT-001C.md` | Dan's upstream 001C report at `0f1edb53`, unchanged |
| `reproduction-laptop-001c/` | Laptop reproduction of 001C (Debian laptop, Dec 2026): cache step, build, step outputs and logs |
| `LICENSE`, `LICENSE-docs` | This repository's licences (MIT for code, CC BY 4.0 for documents), naming both authors |

Result in one line: Lean 4.37.0 accepts the proofs, `AUDIT PASS: 90 constants, 39 theorems, permitted axioms only`, all five script controls fail for their stated reasons, and steps 12–14 match the VPS hashes byte for byte.

001C (derivatives and optimal envelope): 57 registered statements, 22 refutations, 20,000 exact rational tests reproduced byte-identical to the VPS step output, and a full-scope reproduction on the same Debian laptop (20 Dec 2026): all 26 steps PASS at the pinned commit `0f1edb53`, `AUDIT PASS: 170 constants, 99 theorems, permitted axioms only`, every deterministic step matching the VPS hashes. See `VERIFICATION-001C.md` and `reproduction-laptop-001c/`.

A third run on a separate laptop reproduced the full procedure from the official Mathlib cache, including step 09; see `reproduction-laptop/`.

To rebuild: from `lean/`, `lake exe cache get && lake build`, then follow `reproduction/COMMANDS.md`.
