import pandas as pd
from pathlib import Path
import utils as ut

CLEAN_DIR = Path("clean_data")
TRUSTED_DIR = Path("trusted_data")
REJECTED_DIR = Path("rejected/relationships")

TRUSTED_DIR.mkdir(parents=True, exist_ok=True)
REJECTED_DIR.mkdir(parents=True, exist_ok=True)

customers = pd.read_csv(CLEAN_DIR / "clean_customers.csv")
products = pd.read_csv(CLEAN_DIR / "clean_products.csv")
orders = pd.read_csv(CLEAN_DIR / "clean_orders.csv")
order_items = pd.read_csv(CLEAN_DIR / "clean_order_items.csv")
payments = pd.read_csv(CLEAN_DIR / "clean_payments.csv")

# Safety checks: table-level cleaning should already have produced
# unique, non-missing primary keys.
ut.assert_primary_key(customers, "customer_id", "customers")
ut.assert_primary_key(products, "product_id", "products")
ut.assert_primary_key(orders, "order_id", "orders")
ut.assert_primary_key(order_items, "order_item_id", "order_items")
ut.assert_primary_key(payments, "payment_id", "payments")

# Master tables do not depend on another table in this project.
trusted_customers = customers.copy()
trusted_products = products.copy()

# ORDERS -> CUSTOMERS
trusted_orders, rejected_orders = ut.validate_foreign_keys(
    child_df=orders,
    relationships=[
        {
            "child_column": "customer_id",
            "parent_df": trusted_customers,
            "parent_column": "customer_id",
            "parent_name": "customers",
        }
    ],
)

print("\nORDERS RELATIONSHIP VALIDATION")
print(f"Rows before: {len(orders)}")
print(f"Trusted:     {len(trusted_orders)}")
print(f"Rejected:    {len(rejected_orders)}")

rejected_orders.to_csv(
    REJECTED_DIR / "orders_invalid_relationships.csv",
    index=False,
)

# ORDER ITEMS -> TRUSTED ORDERS + PRODUCTS
# Use trusted_orders, not cleaned orders: if an order was rejected,
# its items must not enter the trusted analytical data.
trusted_order_items, rejected_order_items = ut.validate_foreign_keys(
    child_df=order_items,
    relationships=[
        {
            "child_column": "order_id",
            "parent_df": trusted_orders,
            "parent_column": "order_id",
            "parent_name": "trusted_orders",
        },
        {
            "child_column": "product_id",
            "parent_df": trusted_products,
            "parent_column": "product_id",
            "parent_name": "products",
        },
    ],
)

print("\nORDER ITEMS RELATIONSHIP VALIDATION")
print(f"Rows before: {len(order_items)}")
print(f"Trusted:     {len(trusted_order_items)}")
print(f"Rejected:    {len(rejected_order_items)}")

rejected_order_items.to_csv(
    REJECTED_DIR / "order_items_invalid_relationships.csv",
    index=False,
)

# PAYMENTS -> TRUSTED ORDERS
trusted_payments, rejected_payments = ut.validate_foreign_keys(
    child_df=payments,
    relationships=[
        {
            "child_column": "order_id",
            "parent_df": trusted_orders,
            "parent_column": "order_id",
            "parent_name": "trusted_orders",
        }
    ],
)

print("\nPAYMENTS RELATIONSHIP VALIDATION")
print(f"Rows before: {len(payments)}")
print(f"Trusted:     {len(trusted_payments)}")
print(f"Rejected:    {len(rejected_payments)}")

rejected_payments.to_csv(
    REJECTED_DIR / "payments_invalid_relationships.csv",
    index=False,
)

# Final safety checks before export.
ut.assert_primary_key(trusted_customers, "customer_id", "trusted_customers")
ut.assert_primary_key(trusted_products, "product_id", "trusted_products")
ut.assert_primary_key(trusted_orders, "order_id", "trusted_orders")
ut.assert_primary_key(
    trusted_order_items,
    "order_item_id",
    "trusted_order_items",
)
ut.assert_primary_key(trusted_payments, "payment_id", "trusted_payments")

# Export trusted relational tables.
trusted_customers.to_csv(
    TRUSTED_DIR / "trusted_customers.csv",
    index=False,
)
trusted_products.to_csv(
    TRUSTED_DIR / "trusted_products.csv",
    index=False,
)
trusted_orders.to_csv(
    TRUSTED_DIR / "trusted_orders.csv",
    index=False,
)
trusted_order_items.to_csv(
    TRUSTED_DIR / "trusted_order_items.csv",
    index=False,
)
trusted_payments.to_csv(
    TRUSTED_DIR / "trusted_payments.csv",
    index=False,
)

print("\n" + "=" * 60)
print("TRUSTED DATA BUILD COMPLETE")
print("=" * 60)
print(f"Customers:   {len(trusted_customers)} trusted")
print(f"Products:    {len(trusted_products)} trusted")
print(
    f"Orders:      {len(trusted_orders)} trusted | "
    f"{len(rejected_orders)} rejected"
)
print(
    f"Order items: {len(trusted_order_items)} trusted | "
    f"{len(rejected_order_items)} rejected"
)
print(
    f"Payments:    {len(trusted_payments)} trusted | "
    f"{len(rejected_payments)} rejected"
)
print("=" * 60)
print(f"Trusted files saved to: {TRUSTED_DIR}")
print(f"Rejected rows saved to: {REJECTED_DIR}")
