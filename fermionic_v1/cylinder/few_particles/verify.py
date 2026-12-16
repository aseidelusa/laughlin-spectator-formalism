"""Check all auxiliary signs in the three- and four-fermion paper."""
from pathlib import Path
import runpy
if not __debug__:
    raise SystemExit("Run with assertions enabled.")
for script in ["wide","tail","determinants"]:
    runpy.run_path(str(Path(__file__).resolve().with_name(script+".py")),run_name="__main__")
