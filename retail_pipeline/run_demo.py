"""Run the retail data-quality pipeline on bundled fictional records or supplied tables."""

import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


PIPELINE = Path(__file__).resolve().parent
STAGES = (
    "clean_customers.py",
    "clean_products.py",
    "clean_orders.py",
    "clean_order_items.py",
    "clean_payments.py",
    "build_trusted_data.py",
    "merge.py",
    "main.py",
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--out", type=Path, default=PIPELINE.parent / "demo_output",
        help="Parent directory for a new run folder.",
    )
    parser.add_argument(
        "--data-dir", type=Path, default=PIPELINE / "fixtures",
        help="Folder containing the five input CSVs",
    )
    parser.add_argument("--interactive", action="store_true", help="Review conflicting IDs at the terminal.")
    args = parser.parse_args()
    if not args.data_dir.is_dir():
        parser.error(f"Input directory does not exist: {args.data_dir}")

    args.out.mkdir(parents=True, exist_ok=True)
    run_dir = Path(tempfile.mkdtemp(prefix="retail-", dir=args.out.resolve()))
    shutil.copytree(args.data_dir, run_dir / "raw_data")

    env = dict(os.environ, RETAIL_CONFLICT_POLICY="interactive" if args.interactive else "reject")
    print(f"Run folder: {run_dir}", flush=True)
    for stage in STAGES:
        subprocess.run([sys.executable, "-B", str(PIPELINE / stage)], cwd=run_dir, env=env, check=True)

    print(f"Analytics: {run_dir / 'analytics.csv'}")
    print(f"Quality summary: {run_dir / 'quality_summary.json'}")


if __name__ == "__main__":
    main()
