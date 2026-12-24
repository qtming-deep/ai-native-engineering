"""Copy a self-contained starter into a new project directory."""
from argparse import ArgumentParser
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path)
    parser.add_argument("--starter", choices=["python-a2"], default="python-a2")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    source = ROOT / "starters" / args.starter
    target = args.target.resolve()
    if target.exists():
        parser.error("target already exists; refusing to overwrite")
    print(f"{source} -> {target}")
    if not args.dry_run:
        shutil.copytree(source, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".git", "*.db"))
        print("Next: cd to target, run python scripts/check.py, then read README.md.")

if __name__ == "__main__":
    main()
