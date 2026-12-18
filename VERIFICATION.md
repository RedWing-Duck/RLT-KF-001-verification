# RLT-KF-001 verification record

Second check of Dan Hawkley's Lean formalization of Chapter 3 of John Holder's thesis (the normal form, Theorem 3.2, and Corollary 3.3). Read-only toward the upstream: nothing was changed, posted or sent there.

Date: 18 Dec 2026. Upstream: `thinkthoughts/Bounded-Failure-Window`, branch `rlt-kf-001`, head `fe9c1f0`. The VPS replay ran from `75b4136`; `lean/`, `controls/` and `scripts/run_controls.py` are byte-identical between the two commits.

## 1. Verdict

- **Mathematics:** no errors found. Every formal statement matches Chapter 3, every proof reads as sound, and all 13 refutation counterexamples are correct by hand.
- **Lean build:** independently confirmed. Lean 4.37.0 with Mathlib b19a33db (built from source) accepts the proofs; the axiom audit passes with 39 theorems using only `propext`, `Classical.choice`, `Quot.sound`; every negative control fails for its stated reason.
- **Evidence:** both published manifests verify byte for byte, and the manifest hash on the public page matches the report. The deterministic outputs of steps 12, 13 and 14 match the VPS hashes exactly.

## 2. Scope and sources

| Item | Value |
|---|---|
| Public page | https://rlt-fro.now/RLT-KF-001/ (dated 17 Dec 2026) |
| Repository | thinkthoughts/Bounded-Failure-Window, branch rlt-kf-001 |
| Head checked | fe9c1f0 (18 Dec 2026, evidence publication) |
| Lean source replayed on VPS | 75b4136 (17 Dec 2026) |
| Registered thesis text | thesis/Thesis_Draft_full.md at 99ff3d16 |
| Toolchain | leanprover/lean4 v4.37.0 (commit 8ace68f1); Mathlib b19a33db |

## 3. Method

1. Cloned the public branch and read every Lean file in full.
2. Compared each statement in Challenge.lean with the proved statement in NormalForm.lean, and both with Chapter 3.
3. Re-derived the algebra by hand and recomputed every counterexample value.
4. Read the axiom-audit command and the control scripts to check what they would catch.
5. Ran `sha256sum -c` on both evidence manifests and compared the manifest hash with REPORT.md and the public page.
6. Read the VPS core summary (20 stages) and the three SDK/RV logs.
7. Built the project locally and re-ran steps 11–15 with the same commands and hashing as `scripts/reproduce.py` (see `reproduction/`).

## 4. Formal statements against Chapter 3

| Claim | Lean name | How checked | Result |
|---|---|---|---|
| Theorem 3.2: σ²/F = (1 + νq²/4)/(1 + νq/2) | normal_form | Statement compared with thesis and Challenge.lean; algebra re-derived | Matches; proof sound |
| Product form σ² = F·𝒱(ν, q) | variance_eq_floor_mul_V | Read | Sound |
| Excess identity 𝒱 − 1 = νq(q−2)/(4+2νq) | excess_identity | Re-derived | Matches |
| Corollary 3.3: σ² > F iff q > 2 | floor_lt_variance_iff_q | Read | Matches |
| Corollary 3.3, dimensional: σ² > F iff G > 2FΠ | floor_lt_variance_iff_gain | Read | Matches |
| Boundaries q = 0 and q = 2, and only there | V_zero, V_two, V_eq_one_iff, variance_eq_floor_iff | Read | Sound |
| Below the floor iff 0 < q < 2 | V_lt_one_iff | Read | Sound |
| Every ν > 0, q ≥ 0 is reachable (no vacuous statements) | exists_parameters | Witness λ = Σ = 1, Π = ν/2, G = qν/2 checked | Correct |
| Wider gain range: for G > −λ, σ² > F iff G < 0 or G > 2FΠ | floor_lt_variance_iff_of_den_pos | Re-derived | Matches the answer John gave Dan |

All proved theorems carry the positivity hypotheses they need (λ > 0, Σ > 0, Π > 0, G ≥ 0), so Lean's x/0 = 0 rule cannot make any of them true by accident. Count: 25 theorems in NormalForm.lean, all matching thesis Chapter 3 and Challenge.lean.

## 5. Negative controls

| Control | Change | Counterexample (hand value) | Result |
|---|---|---|---|
| NC-01 | νq²/2 for νq²/4 | 3/4 vs 1 at λ=Σ=Π=G=1 | Correct |
| NC-02 | νq/4 for νq/2 | 3/4 vs 1 | Correct |
| NC-03 | ν without factor 2 | 3/4 vs 5/6 | Correct |
| NC-04 | excess denominator 2+2νq | −1/6 vs −1/4 | Correct |
| NC-05 | threshold 1 | 𝒱 = 25/28 at q = 3/2 | Correct |
| NC-06 | threshold 3 | 𝒱 = 41/36 at q = 5/2 | Correct |
| NC-07 | q ≥ 2 | 𝒱 = 1 at q = 2 | Correct |
| NC-08 | weak both sides | 𝒱 = 1 at q = 0 | Correct |
| NC-09 | ν ≥ 0 | 𝒱 = 1 at ν = 0 | Correct |
| NC-10 | ν sign dropped | 𝒱 = 3/2 at ν = −1, q = 1 | Correct |
| NC-11 | G ≥ 0 replaced by λ+G > 0 | σ² = 9/4 at G = −1/2 | Correct |
| NC-12 | λ > 0 dropped | σ² = 3, F = −1 at λ = −1 | Correct |
| NC-13 | Π ≥ 0 | 1/2 vs 1; relies on x/0 = 0, labelled as such | Correct |

Script controls, run locally (step 13, `RESULT PASS`):

| File | Expected | Observed |
|---|---|---|
| FS01_true_statement_failed_script | Lean rejects the script | exit 1, ``Tactic `rfl` failed`` |
| FS02_false_statement_rejected | Lean rejects | exit 1, `Type mismatch` |
| FS03_missing_hypothesis_rejected | Lean rejects | exit 1, `failed to prove positivity/nonnegativity/nonzeroness` |
| AX01_sorry | Lean accepts with a warning; audit refuses | exit 1, only error `AUDIT FAIL: RLT.KF001.ax01 depends on sorryAx` |
| AX02_new_axiom | Audit refuses | exit 1, only audit errors, incl. `AUDIT FAIL: RLT.KF001.crossing_at_one is a declared axiom` |
| ChallengeWrong.lean (threshold-1 decoy) | Builds, statement admitted | builds; 1 ``declaration uses `sorry` `` (Challenge.lean: 11) |

## 6. Lean build (local run, 18 Dec 2026)

`#kf_audit` output (full text in `reproduction/step-outputs/11-lean-build.stdout.txt`):

```
AUDIT PASS: 90 constants, 39 theorems, permitted axioms only
```

39 = 25 theorems in `RLT.KF001` + 14 in `RLT.KF001.Controls`; each line reads `AXIOMS [Classical.choice, Quot.sound, propext]`.

Steps 11–15 against `evidence/vps-acceptance/core-summary.json`:

| Step | Local result | stdout SHA-256 vs VPS | stderr |
|---|---|---|---|
| 11 lake build RltKf001 | PASS (both expected lines present) | differs: `2e0498cf…` vs `0fe7e0fc…` | match (empty) |
| 12 PrintAxioms | PASS | **match** `9d23cebc7f86a6cd3494d4887fe5cd89519a83a60707a9cc687de1d9f848505c` | match |
| 13 negative controls | PASS | **match** `29c27532cb3c49c6c3ee2a5d694b732512a517368cc143a055bcf748ea2d63cf` | match |
| 14 leanchecker | PASS | **match** (empty output) | match |
| 15 Challenge, ChallengeWrong | PASS | differs: `4a569899…` vs `9d4d39b7…` | match (empty) |

Steps 11 and 15 cannot match byte for byte: lake prints per-module wall-clock times (e.g. `Built RltKf001.NormalForm (1.8s)`). Their content is as expected.

Deviations from the published procedure: the toolchain came from the GitHub release rather than release.lean-lang.org, and Mathlib was built from source because cache.mathlib.org was unreachable, so step 09 (`lake exe cache get`) was not reproduced.

## 7. Evidence and hashes

| Check | Result |
|---|---|
| VPS acceptance manifest, 11 files | All OK |
| Author-reconciliation manifest, 11 files | All OK |
| Manifest SHA-256 (7ff04425…2c6b) vs REPORT.md and public page | Same in all three |
| Core stages | 20 of 20 PASS from clean commit 75b4136, no working-tree changes |
| SDK/RV stages 18–20 | Each log ends RESULT PASS; workspace 7 of 7 obligations satisfied; replay REPRODUCED |
| 23/23 stages claim | Supported: 20 core + 3 SDK/RV |
| 23,754 export records | Developer-run counts, as REPORT.md says; not in the VPS logs |
| Backend binaries | Hashes recorded; REPORT.md says source-to-binary provenance is still open |
| RLT-RV status | INCOMPLETE: KF-R01–R07 VERIFIED_PASS, KF-R08 CLAIMED_PASS (human reading), KF-R09 UNRESOLVED, stated on the page |

## 8. Thesis copy and author reading

- The pinned thesis text matched John's main branch byte for byte in the 18 Dec site audit; not rechecked here.
- The author-reading summary (KF-R08) is a recipient-relayed summary of John's email. John confirmed on 18 Dec that it is accurate and current.
- REPORT.md states that Claude wrote the Lean files and scripts at Dan's direction. Lean's kernel checks the proofs, so this does not affect the result.

## 9. Still not verified

1. Mathlib cache step 09 (`lake exe cache get`): cache host unreachable here; Mathlib was built from source instead.
2. The 23,754 export-record counts (developer-run only).
3. Source-to-binary provenance of the OxiLean and Nanoda backends.
4. Proposition 3.1, that the formula is the relay's stationary variance: a premise outside the Lean work by design.


## Addendum (added at packaging, 18 Dec 2026)

After this record was written, the procedure was run once more on a third
machine (a Debian laptop), with the Mathlib cache reachable: `lake exe cache
get` succeeded, so item 1 of section 9, the cache step, is now reproduced as
well. Steps 11-15 passed there, with steps 12-14 matching the VPS hashes
byte for byte. See `reproduction-laptop/`. The rest of section 9 stands as
written.
