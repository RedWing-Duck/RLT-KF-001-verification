# Full-scope reproduction of RLT-KF-001C (Debian laptop, 20 Dec 2026)

A full reproduction of the RLT-KF-001C published procedure on a second
machine: John Holder's Debian 13 laptop (Linux 6.12, x86_64), independent of
Dan Hawkley's VPS. Run by John's assistant over SSH, 20 Dec 2026, started
5:14 PM ET, completed about 6:38 PM ET. Unlike the 18 Dec 2026 laptop run of
001A/B (`../reproduction-laptop/`, core scope), this run covers the full
26-step scope, including the RLT SDK / RLT-RV steps 17–20, with the three
backend programs built from their pinned sources on the laptop the same day.

This is a machine-checked reproduction by the thesis author. It is not an
external review.

## Environment

- Machine: Debian 13 laptop, Linux 6.12.107+deb13-amd64, x86_64
  (`environment.txt`); Python 3.13.5; Lean 4.37.0 via elan, as pinned by
  `rlt-kf-001c/lean/lean-toolchain` in the snapshot.
- Source: a fresh clone of upstream `thinkthoughts/Bounded-Failure-Window`
  checked out at the pinned commit
  `0f1edb531d3dda2fb252469502f995017ac444eb`; the run's own summary records
  0 local changes (`source-commit.txt`, `summary.json`).
- Comparison reference: Dan's sealed VPS acceptance summary inside the
  pinned tree itself, `rlt-kf-001c/evidence/vps-acceptance/summary.json`
  (upstream data, included in the snapshot folder). Its companion
  `SHA256SUMS` was checked in the clone before the run: 62 of 62 entries OK.

## Backends (built on the laptop from pinned sources)

The full scope needs three backend programs. Following the upstream 001A/B
README's recipe, they were built on the laptop on 20 Dec 2026:

- RLT SDK 0.1.0.dev3 (RLT kernel `06763c72114953a9b1f2251b8e7d993aae9674a6`),
  from `thinkthoughts/rlt-rv` at `e3d413b`, installed to `~/kf-sdk`.
- OxiLean `oxilean-verify`, from `thinkthoughts/oxilean`, branch
  `rlt-oxi-001`, installed to `~/kf-oxi`.
- Nanoda `rlt-oxi-nanoda-perdecl`, "pinned" variant, built through rlt-rv's
  backend script, installed to `~/kf-nanoda`.

Their SHA-256 digests are in `backend-sha256.txt` in this folder. As Dan's
own REPORT.md notes of his developer run: locally built backend digests
differ from the VPS install digests, and that establishes neither identity
nor difference of behaviour. No identity with the VPS binaries is claimed.

## What ran

The bundle's own one-command reproduction, at full scope:

    python3 rlt-kf-001c/scripts/reproduce.py <output dir>

in a fresh working directory (`kf001c-laptop.gbZwD9` on the laptop), with
the three backend paths exported. All 26 steps ran: upstream and source
checks, the exact-arithmetic Part G and envelope checks, the Mathlib cache
step, the Lean build, PrintAxioms, the negative controls, leanchecker, the
challenge build, the exports and their registration check, the statement
digests, the 001B-definition reuse check, and the RLT workspace and RLT-RV
runs. Per-step stdout and stderr are in `step-outputs/`; the machine
summary is `summary.json`; the step list with timings is `run.log`.

## Results (all 26 steps PASS; hashes against the sealed VPS summary)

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

Final line of the run:

    REPRODUCTION PASS (scope full, commit 0f1edb531d3d, 0 local changes)

Step 09 audit line, from `step-outputs/09-lean-build.stdout.txt`:

    AUDIT PASS: 170 constants, 99 theorems, permitted axioms only

Every deterministic step matches the VPS byte for byte, including the
PrintAxioms output (step 10: every theorem resting only on
`[propext, Classical.choice, Quot.sound]`) and the step-05 exact check.
The "differs" entries are the expected host classes: build wall-clock lines
(09, 13), the cache download log (07), a git progress line on stderr (03c),
and host, path and backend-digest lines in the baseline and RLT steps
(01, 19, 20). Step 06 (lean version) matched this time; on 18 Dec its
analogue differed by host lines.

## Process note: the earlier run the same day

An earlier run on 20 Dec 2026 (working directory `kf001c-laptop.9VWD8c`)
recorded INCONCLUSIVE, for a mechanical reason on our side: the launcher's
PATH held `~/.elan/bin` but not `~/.local/bin`, where `uv` lives, so steps
03a, 03b and 04 were marked NOT_RUN ("command not found: uv") and the
script's rule (overall PASS only if every step passes) did the rest. The
other 23 steps passed. The three skipped steps were then run by hand with
the script's exact commands: all exited 0, step 04 printed "Part G: PASS",
and their output hashes match the VPS entries byte for byte. That run's
summary was not edited. The clean rerun recorded here, with the PATH fixed,
supersedes it; the full account is in `../VERIFICATION-001C.md`.

## Conclusion

The published 001C procedure reproduces end to end, at full scope, on this
machine, from the official Mathlib cache and with locally built backends.
Together with Dan's VPS acceptance run and his developer run
(`rlt-kf-001c/evidence/run-72a5c93/` in the snapshot), the RLT-KF-001C
result now stands on three machines.
