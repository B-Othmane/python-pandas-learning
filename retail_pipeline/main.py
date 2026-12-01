"""Derive item metrics and export the retail data-quality summary."""

import json
from pathlib import Path

import pandas as pd


def rejected_count(directory: str, pattern: str) -> int:
    return sum(len(pd.read_csv(file)) for file in Path(directory).glob(pattern))


def main() -> None:
    items = pd.read_csv("output.csv")
    for column in ("signup_date", "order_date"):
        items[column] = pd.to_datetime(items[column], errors="coerce", format="mixed")

    items["item_revenue"] = items["quantity"] * items["selling_unit_price"]
    items["item_cogs"] = items["quantity"] * items["unit_cost"]
    items["item_gross_profit"] = items["item_revenue"] - items["item_cogs"]
    items["price_difference"] = items["selling_unit_price"] - items["catalog_unit_price"]
    baseline = items["catalog_unit_price"].where(items["catalog_unit_price"].gt(0))
    items["price_difference_pct"] = 100 * items["price_difference"] / baseline
    items.to_csv("analytics.csv", index=False)

    key_columns = ("customer_id", "product_id", "order_id")
    tracked_fields = ("quantity", "selling_unit_price", "unit_cost", "order_date", "city", "category")
    summary = {
        "analytic_rows": len(items),
        "unique_keys": {column: int(items[column].nunique()) for column in key_columns},
        "missing_fields": {
            column: {
                "rows": int(items[column].isna().sum()),
                "pct": round(100 * items[column].isna().mean(), 2) if len(items) else None,
            }
            for column in tracked_fields
        },
        "rejected_rows": {
            "missing_required_id": rejected_count("rejected_data", "*_missing_ids.csv"),
            "conflicting_id": rejected_count("rejected_data", "*_conflicts.csv"),
            "invalid_relationship": rejected_count("rejected/relationships", "*.csv"),
        },
    }
    report = json.dumps(summary, indent=2)
    Path("quality_summary.json").write_text(report + "\n", encoding="utf-8")
    print(report)


if __name__ == "__main__":
    main()
