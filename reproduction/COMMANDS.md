# Commands run (18 Dec 2026, Claude Code cloud container, Linux x86_64, 4 cores, 15 GB RAM)

```sh
# 1. Source
git clone -b rlt-kf-001 https://github.com/thinkthoughts/Bounded-Failure-Window
git -C Bounded-Failure-Window rev-parse HEAD      # fe9c1f04d77353424c83ce28f28cf061ddfd6a3f

# 2. Toolchain. elan was installed with the standard elan-init.sh, but the session network blocked
#    release.lean-lang.org, so the official v4.37.0 release was taken from GitHub and linked into elan:
curl -sSfL -o lean.tar.zst https://github.com/leanprover/lean4/releases/download/v4.37.0/lean-4.37.0-linux.tar.zst
#    (unpacked with Python zstandard + tarfile into /root/lean-tc)
elan toolchain link leanprover/lean4:v4.37.0 /root/lean-tc/lean-4.37.0-linux
lean --version   # Lean (version 4.37.0, x86_64-unknown-linux-gnu, commit 8ace68f13a4e75a6379035dc8cb6366221ca8c1d, Release)

# 3. Mathlib. `lake exe cache get` failed: cache.mathlib.org is blocked in this session (step 09 NOT reproduced).
#    Mathlib b19a33db and its dependencies were built from source instead:
cd Bounded-Failure-Window/rlt-kf-001/lean
lake build RltKf001        # 6683 jobs, exit 0, ~40 min -> build-full.log

# 4. Steps 11-15 as in scripts/reproduce.py (same commands, same stdout/stderr capture and SHA-256).
#    Project outputs were removed first so step 11 rebuilds only RltKf001, as on the VPS (Mathlib from cache):
rm -rf .lake/build/lib/lean/RltKf001* .lake/build/ir/RltKf001*
python3 -I steps.py <logdir> [<path to lean/>]     # -> step-outputs/
```

`steps.py` runs, from `lean/`:

| Step | Command |
|---|---|
| 11 | `lake build RltKf001` |
| 12 | `lake env lean ../controls/PrintAxioms.lean` |
| 13 | `python3 -I ../scripts/run_controls.py` |
| 14 | `lake env $(lake env lean --print-prefix)/bin/leanchecker RltKf001.NormalForm RltKf001.NegativeControls` |
| 15 | `lake build Challenge ChallengeWrong` |

Step 13 runs `scripts/run_controls.py`; the hash comparison in `steps.py` reads `evidence/vps-acceptance/core-summary.json` from the upstream checkout.
