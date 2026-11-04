#!/usr/bin/env python3
"""Run every test suite in tests/ and print a grand total.

Needs Pillow and numpy installed (the worker requirements). Usage:
    python tests/run_all.py
"""
import glob, os, re, subprocess, sys

here = os.path.dirname(os.path.abspath(__file__))
suites = sorted(glob.glob(os.path.join(here, "smoke_test.py")) + glob.glob(os.path.join(here, "test_*.py")))
tp = tf = 0
bad = []
for s in suites:
    r = subprocess.run([sys.executable, s], capture_output=True, text=True, cwd=os.path.dirname(here))
    out = (r.stdout or "") + (r.stderr or "")
    m = re.findall(r"(\d+) passed, (\d+) failed", out)
    p, f = (int(m[-1][0]), int(m[-1][1])) if m else (0, 0)
    if r.returncode != 0 or not m or f:
        bad.append(os.path.basename(s))
    tp += p; tf += f
    print(f"{os.path.basename(s):28s} {p:4d} passed, {f} failed" + ("" if r.returncode == 0 and m else "  (ERROR)"))
print(f"TOTAL {tp} passed, {tf} failed across {len(suites)} suites")
sys.exit(1 if bad else 0)
