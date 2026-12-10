#!/usr/bin/env python3
"""Smoke tests for build_timeline.py. Run: python tests/run_tests.py"""
import json, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).parent
SCRIPT = HERE.parent / "scripts" / "build_timeline.py"
PLAN = HERE / "sample-plan.json"


def run(*args):
    return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True)


def check(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + ("" if cond else f"\n  {detail}"))
    return cond


ok = True
r = run(str(PLAN), "--mode", "backward", "--today", "2026-12-10")
ok &= check("backward runs", r.returncode == 0, r.stderr)
ok &= check("backward: critical path printed", "Critical path" in r.stdout, r.stdout)
ok &= check("backward: post-anchor step starts at anchor",
            "| P29 |" in r.stdout and "2027-06-01 | 2027-07-13" in r.stdout, r.stdout)
ok &= check("backward: no owner flagged", "no owner" in r.stdout, r.stdout)
ok &= check("backward: blackout flagged", "overlaps Rainy season" in r.stdout, r.stdout)

r = run(str(PLAN), "--mode", "backward", "--today", "2027-03-01")
ok &= check("backward: does not fit when today is late", "does not fit" in r.stdout, r.stdout)

r = run(str(PLAN), "--mode", "backward", "--today", "2026-08-01")
ok &= check("backward: fits when today is early", r.returncode == 0 and "does not fit" not in r.stdout, r.stdout)
ok &= check("backward: done step shows done date", "| P01 |" in r.stdout and "2026-11-20 | 2026-11-20" in r.stdout, r.stdout)

r = run(str(PLAN), "--mode", "forward", "--today", "2026-12-10")
ok &= check("forward runs", r.returncode == 0 and "Earliest possible start" in r.stdout, r.stderr + r.stdout)

plan = json.loads(PLAN.read_text())
plan["steps"][2]["weeks"] = None
with tempfile.TemporaryDirectory() as t:
    p = Path(t) / "plan.json"
    p.write_text(json.dumps(plan))
    r = run(str(p), "--mode", "forward", "--today", "2026-12-10")
    ok &= check("unconfirmed duration stops the script", r.returncode != 0 and "P08" in (r.stderr + r.stdout), r.stderr)
    r = run(str(p), "--mode", "forward", "--today", "2026-12-10", "--allow-unconfirmed")
    ok &= check("allow-unconfirmed marks a draft", r.returncode == 0 and "DRAFT" in r.stdout and "unconfirmed" in r.stdout, r.stderr + r.stdout)

sys.exit(0 if ok else 1)
