import pandas as pd

customers = pd.read_csv("trusted_data/trusted_customers.csv")
order_items = pd.read_csv("trusted_data/trusted_order_items.csv")
orders = pd.read_csv("trusted_data/trusted_orders.csv")
products = pd.read_csv("trusted_data/trusted_products.csv")

order_items = order_items.rename(
    columns={
        "unit_price": "selling_unit_price"
    }
)

products = products.rename(
    columns={
        "unit_price": "catalog_unit_price"
    }
)

# Start from order_items:
# one row in the final analytical dataset = one order item.
df = order_items.merge(
    orders,
    on="order_id",
    how="left",
    validate="many_to_one"
)

# Each order belongs to one customer.
df = df.merge(
    customers,
    on="customer_id",
    how="left",
    validate="many_to_one"
)

# Each order item refers to one product.
df = df.merge(
    products,
    on="product_id",
    how="left",
    validate="many_to_one"
)

if len(df) != len(order_items) or not df["order_item_id"].is_unique:
    raise ValueError("The final table must contain one row per trusted order item.")

df.to_csv(
    "output.csv",
    index=False
)
