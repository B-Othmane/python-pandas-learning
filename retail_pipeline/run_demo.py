"""Run the retail data-quality pipeline on bundled fictional records."""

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
    parser.add_argument("--interactive", action="store_true", help="Review conflicting IDs at the terminal.")
    args = parser.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    run_dir = Path(tempfile.mkdtemp(prefix="retail-", dir=args.out.resolve()))
    shutil.copytree(PIPELINE / "fixtures", run_dir / "raw_data")

    env = dict(os.environ, RETAIL_CONFLICT_POLICY="interactive" if args.interactive else "reject")
    print(f"Run folder: {run_dir}", flush=True)
    for stage in STAGES:
        subprocess.run([sys.executable, "-B", str(PIPELINE / stage)], cwd=run_dir, env=env, check=True)

    print(f"Analytics: {run_dir / 'analytics.csv'}")
    print(f"Quality summary: {run_dir / 'quality_summary.json'}")


if __name__ == "__main__":
    main()
