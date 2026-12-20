# RLT-KF-001C verification record

Machine-checked reproduction by John Holder (the thesis author) of Dan Hawkley's
RLT-KF-001C: partial derivatives of the normal form, the stationary point
q⋆(ν) = 2/(1 + √(1 + ν)), the envelope identity 𝒱(ν, q⋆) = q⋆, monotonicity
and boundary behaviour, and the algebraic parts of Proposition 3.5 and
Lemma 3.6, on the accepted 001A/B definitions. This is a reproduction, not an
external review. Read-only toward the upstream: nothing was changed, posted or
sent there.

Date: 20 Dec 2026. Upstream: `thinkthoughts/Bounded-Failure-Window`, folder
`rlt-kf-001c/`, pinned commit `0f1edb531d3dda2fb252469502f995017ac444eb`
(branch `rlt-kf-001c` from the accepted 001A/B baseline `fe9c1f04`; registration
`c36b700` before any proof; implementation `72a5c93`; Dan's VPS acceptance run
from `b76bd4f1fdbb69728a0cde52720f0dd143ff89ef`, sealed in
`evidence/vps-acceptance/`). The snapshot in this repository is at
`rlt-kf-001c/`; Dan's report is `REPORT-001C.md`.

## Counts against Dan's published values

| Published | Checked | Result |
|---|---|---|
| 57 registered statements | `scripts/targets.py` TARGETS; `lean/ChallengeC.lean` statements; laptop Lean build (below) | 57 / 57, kernel-accepted |
| 22 refutations | `targets.py` CONTROLS (ncC01–ncC22); laptop negative-controls step | 22, all rejected as registered |
| 20,000 exact rational tests | `symbolic/envelope_independent.py` rerun: 22 identities equal, 10 altered unequal, 20,000 sign/envelope tests + 6,285 monotonicity pairs, 0 bad, `RESULT PASS`, exit 0 | reproduced; stdout SHA-256 `75bf0989…` byte-identical to the VPS step-05 log, on the VM and again in the laptop run |
| 26/26 VPS stages | `evidence/vps-acceptance/summary.json` + `run.log` | PASS, scope full, commit b76bd4f1, 0 local changes (Dan's run) |
| 62 checksums | `evidence/vps-acceptance/SHA256SUMS` | 62 entries, full check in the pinned clone on the laptop: 62 of 62 OK (the snapshot copy in this repository re-verifies 62 of 62; the companion `run-72a5c93` sums re-verify 66 of 66) |

## Laptop reproduction (Debian laptop, 20 Dec 2026)

The full published procedure, all 26 steps, run on John Holder's Debian 13
laptop (Linux 6.12.107+deb13-amd64, x86_64; Python 3.13.5; Lean 4.37.0 via
elan as pinned), in a fresh clone at the pinned commit with 0 local changes.
Working directory `kf001c-laptop.gbZwD9`; started 5:14 PM ET, completed about
6:38 PM ET. Evidence: `reproduction-laptop-001c/` in this repository
(`summary.json`, `run.log`, per-step outputs, this section's table).

The full scope needs the three RLT backend programs. They were built on the
laptop the same day from the pinned sources, following the upstream 001A/B
README's recipe: RLT SDK 0.1.0.dev3 (RLT kernel
`06763c72114953a9b1f2251b8e7d993aae9674a6`) from `thinkthoughts/rlt-rv` at
`e3d413b`; OxiLean `oxilean-verify` from `thinkthoughts/oxilean`, branch
`rlt-oxi-001`; Nanoda `rlt-oxi-nanoda-perdecl`, "pinned" variant. Digests
(`reproduction-laptop-001c/backend-sha256.txt`):

- `kf-sdk/venv/bin/python`: `889c603f0d17cb54060951bcf4c4f9b8c9ebd9e52b392c70209bbb9755d797d9`
- `kf-oxi/oxilean-verify`: `f02cf38a25681d28b0e1da12e06287cc75da72afb19449fbc4271ff42935ff2f`
- `kf-nanoda/rlt-oxi-nanoda-perdecl`: `b08ddaba83786fec6f6d23ea68d66c1b3b2a86b8eff0b92cbf11bd93239e560a`

Dan's own REPORT.md notes of his developer run that locally built backend
digests differ from the VPS install digests, and that this establishes
neither identity nor difference of behaviour. The same holds here: no
identity with the VPS binaries is claimed.

Result: **REPRODUCTION PASS (scope full, commit 0f1edb531d3d, 0 local
changes)** — all 26 steps PASS. Step hashes against Dan's sealed VPS
summary, exactly as the run's comparison printed:

| Step | Outcome | stdout vs VPS | stderr vs VPS |
|---|---|---|---|
| 01-upstream-and-baseline | PASS | differs | MATCH |
| 02a-sources-001b | PASS | MATCH | MATCH |
| 02b-sources-001c | PASS | MATCH | MATCH |
| 03a-venv | PASS | MATCH | MATCH |
| 03b-packages | PASS | MATCH | MATCH |
| 03c-scratch-clone | PASS | MATCH | differs |
| 03d-scratch-checkout | PASS | MATCH | MATCH |
| 04-task14-partG | PASS | MATCH | MATCH |
| 05-envelope-independent | PASS | MATCH | MATCH |
| 06-lean-version | PASS | MATCH | MATCH |
| 07-mathlib-cache | PASS | differs | differs |
| 08a-manifest-unchanged | PASS | MATCH | MATCH |
| 08b-manifest-matches-001b | PASS | MATCH | MATCH |
| 09-lean-build | PASS | differs | MATCH |
| 10-print-axioms | PASS | MATCH | MATCH |
| 11-negative-controls | PASS | MATCH | MATCH |
| 12-leanchecker | PASS | MATCH | MATCH |
| 13-challenge-build | PASS | differs | MATCH |
| 14-challenge-generated | PASS | MATCH | MATCH |
| 14b-challenge-unchanged | PASS | MATCH | MATCH |
| 15-exports | PASS | MATCH | MATCH |
| 16-exports-registered | PASS | MATCH | MATCH |
| 17-statement-digests | PASS | MATCH | MATCH |
| 18-reuse-001b-definitions | PASS | MATCH | MATCH |
| 19-rlt-workspace | PASS | differs | MATCH |
| 20-rlt-rv | PASS | differs | MATCH |

Audit line (step 09): `AUDIT PASS: 170 constants, 99 theorems, permitted
axioms only`. The deterministic steps (05, 10, 11, 12, 14, 14b, 15, 16, 17,
18, and the source, manifest and package steps) match the VPS byte for byte.
The "differs" entries are the expected host classes: build wall-clock lines
(09, 13), the cache download log (07), a git progress line on stderr (03c),
and host, path and backend-digest lines (01, 19, 20).

Process note, for the record: an earlier run the same day (working directory
`kf001c-laptop.9VWD8c`) recorded INCONCLUSIVE, only because the launcher's
PATH missed `~/.local/bin`, where `uv` lives, so steps 03a, 03b and 04 were
marked NOT_RUN. Its other 23 steps passed; the three skipped steps were run
by hand with the script's exact commands, all exited 0 (step 04 ending
"Part G: PASS"), and their hashes match the VPS entries byte for byte. That
run's summary was not edited. The clean rerun above supersedes it.

## Boundary and related records

Boundary, as registered: Proposition 3.1, the Riccati covariance reading and
Kalman–Bucy optimality over all estimators are premises; KC-R10/R11 UNRESOLVED,
overall INCOMPLETE as registered. Author reading of 001C: answers to Dan's
eight author questions sent 20 Dec 2026.

Separately, and not part of this reproduction: the external audit of the
upstream repository and the thesis by Noah Cohen (report dated 20 Dec 2026)
was sent to Dan on 20 Dec 2026, and Dan registered it separately from the
formalization and the computational evidence
(https://rlt-fro.now/RLT-KF-001/external-audit/). Nothing in this record
rests on it.

## Still not verified

- Backend source-to-binary provenance: the laptop backends were built here
  from the pinned sources and their digests are recorded above, but no
  identity with Dan's VPS backend binaries is established, and the external
  checker binary provenance item from the 001A/B record stays open.
- The export record counts in REPORT.md (17,483 proof records, 17,602
  refutation records, replayed through OxiLean and Nanoda) are Dan's
  published values. The laptop run's export, registration and replay steps
  (15, 16, 19, 20) all passed; the records themselves were not independently
  recounted here.
- Proposition 3.1 remains a premise, as registered (see Boundary).
