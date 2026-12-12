"""Replay the exact spherical gap certificates with Python's standard library."""
from argparse import ArgumentParser
from hashlib import sha256
from multiprocessing import get_all_start_methods
from pathlib import Path
import subprocess
import sys


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=1,
                        help="parallel processes for the interval checks on systems supporting fork")
    parser.add_argument("--core-only", action="store_true",
                        help="replay the independent norm-bound proof, which gives the endpoint at Q >= 10^11")
    args = parser.parse_args()
    if sys.flags.optimize:
        parser.error("Run Python without -O so certificate assertions are enabled.")
    if args.workers < 1:
        parser.error("--workers must be positive.")
    if args.workers > 1 and "fork" not in get_all_start_methods():
        parser.error("Use --workers 1 on this platform.")
    base = Path(__file__).resolve().parent
    hashes = {
        "eff14b.json.gz": "09d1eb9b2e57d4b0c751ccf091e70b2f696661131c27c6ec6bd9f6c1bd64e693",
        "effHalf12a.json.gz": "a0edc412fe0225a5652af0ec9c31d2e6ca1b89503376cedf7e4e7e8e473f956c",
    }
    for name, expected in hashes.items():
        digest = sha256((base / "certificate" / name).read_bytes()).hexdigest()
        if digest != expected:
            raise ValueError(f"Unexpected certificate digest for {name}: {digest}")
    print("Both frozen integer-factor packages match their SHA-256 digests.", flush=True)
    # Each precision setting is local to its own exact calculation.
    python = [sys.executable, "-B", "-u"]
    subprocess.run([*python, str(base / "checker" / "gram.py")], check=True)
    if args.core_only:
        print("PASS: independent large-flux norm-bound verification.")
        return
    subprocess.run([*python, str(base / "checker" / "interval.py"),
                    "--workers", str(args.workers)], check=True)
    print("PASS: both stated flux thresholds, analytic-tail arithmetic, and physical gap coefficients.")


if __name__ == "__main__":
    main()
