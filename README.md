# RLT-KF-001 verification (private copy)

Private verification copy for John Holder's review of RLT-KF-001, the Lean formalization of thesis Chapter 3 (Theorem 3.2, Corollary 3.3) by Dan Hawkley / RLT-FRO. Not a fork and not for redistribution; the upstream is `thinkthoughts/Bounded-Failure-Window`, branch `rlt-kf-001`.

| Path | What it is |
|---|---|
| `VERIFICATION.md` | The verification record: hand checks, local Lean build, hash comparison with the VPS run, open items |
| `lean/`, `controls/`, `scripts/run_controls.py` | Unchanged snapshot of the upstream at `fe9c1f0` (see each `SOURCE.md`) |
| `REPORT.md` | Dan's upstream report at `fe9c1f0`, unchanged (see `REPORT.SOURCE.md`) |
| `reproduction/` | Commands run, full build log, step 11–15 outputs, `SHA256SUMS` |
| `LICENSE`, `LICENSE-docs` | The upstream repository's licenses (MIT for code, CC BY 4.0 for documents) |

Result in one line: Lean 4.37.0 accepts the proofs, `AUDIT PASS: 90 constants, 39 theorems, permitted axioms only`, all five script controls fail for their stated reasons, and steps 12–14 match the VPS hashes byte for byte.

To rebuild: from `lean/`, `lake exe cache get && lake build`, then follow `reproduction/COMMANDS.md`.
