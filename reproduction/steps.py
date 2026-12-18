import hashlib, json, os, re, subprocess, sys, time
from pathlib import Path
LEAN = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("/home/user/Bounded-Failure-Window/rlt-kf-001/lean"); KF = LEAN.parent
LOGS = Path(sys.argv[1]); sha = lambda b: hashlib.sha256(b).hexdigest()
ref = {s["step"]: s for s in json.load(open(KF/"evidence/vps-acceptance/core-summary.json"))["steps"]}
def step(name, argv, expect=()):
    t0=time.time(); cp = subprocess.run([str(a) for a in argv], cwd=LEAN, capture_output=True)
    text=(cp.stdout+cp.stderr).decode("utf-8","replace"); missing=[e for e in expect if not re.search(e,text,re.M)]
    (LOGS/f"{name}.stdout.txt").write_bytes(cp.stdout); (LOGS/f"{name}.stderr.txt").write_bytes(cp.stderr)
    r=ref[name]; so,se=sha(cp.stdout),sha(cp.stderr)
    print(f"{'PASS' if cp.returncode==0 and not missing else 'FAIL'} {name} exit={cp.returncode} missing={missing} {time.time()-t0:.1f}s")
    print(f"   stdout {so} {'MATCH' if so==r['stdout_sha256'] else 'differs (VPS '+r['stdout_sha256'][:16]+'…)'}")
    print(f"   stderr {se} {'MATCH' if se==r['stderr_sha256'] else 'differs (VPS '+r['stderr_sha256'][:16]+'…)'}")
step("11-lean-build", ["lake","build","RltKf001"], [r"AUDIT PASS: \d+ constants, 39 theorems, permitted axioms only", r"^Build completed successfully"])
step("12-print-axioms", ["lake","env","lean","../controls/PrintAxioms.lean"], [r"'RLT\.KF001\.normal_form' depends on axioms: \[propext, Classical\.choice, Quot\.sound\]"])
step("13-negative-controls", ["/usr/bin/python3","-I",KF/"scripts/run_controls.py"], [r"^RESULT PASS$"])
prefix = subprocess.run(["lake","env","lean","--print-prefix"],cwd=LEAN,capture_output=True,text=True).stdout.strip()
step("14-leanchecker", ["lake","env",f"{prefix}/bin/leanchecker","RltKf001.NormalForm","RltKf001.NegativeControls"])
step("15-challenge-build", ["lake","build","Challenge","ChallengeWrong"], [r"declaration uses `sorry`"])
