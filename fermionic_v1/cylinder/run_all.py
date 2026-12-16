"""Reproduce the proof checks, supplements and independent arithmetic audits."""
import subprocess
import sys
from pathlib import Path

if not __debug__ or sys.version_info<(3,10):
    raise SystemExit("Use Python 3.10 or newer with assertions enabled.")

root=Path(__file__).resolve().parent
for script in [
    "independent/tables.py", "verify.py", "independent/quartet_rows.py",
    "three_particles/check.py", "few_particles/verify.py", "few_particles/independent.py",
    "limitation/obstruction_check.py", "asymptotic/verify_asymptotic.py",
    "independent/new_audit.py fermion_cylinder.tex 148", "examples.py"
]:
    print("\nRunning",script,flush=True)
    subprocess.run([sys.executable,"-B","-u",*script.split()],cwd=root,check=True)
print("\nAll proof checks and independent arithmetic audits completed.")
