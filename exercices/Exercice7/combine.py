import pandas as pd
import utils as ut

products = pd.read_csv("clean_products.csv")
stores = pd.read_csv("clean_stores.csv")
transactions = pd.read_csv("clean_transactions.csv")


invalid_product_mask = transactions["product_id"].isin(products["product_id"]) == False
invalid_store_mask = transactions["store_id"].isin(stores["store_id"]) == False

invalid_products = transactions[invalid_product_mask]
invalid_stores = transactions[invalid_store_mask]

print(invalid_products.to_string())
print(invalid_stores.to_string())

transactions = transactions[~invalid_product_mask].copy()
transactions = transactions[~invalid_store_mask].copy()


transactions = ut.resolve_conflicting_ids(
    transactions,
    "transaction_id"
)

print(
    "Remaining duplicate IDs:",
    transactions["transaction_id"].duplicated().sum()
)


df = transactions.merge(
    products,
    on="product_id",
    how="left"
)

df = df.merge(
    stores,
    on="store_id",
    how="left"
)

## BUSINESS DECISIONS:
# Unite price can be 0 if some products are set to be free of charge by store owner,
# but the cost can definitely not be 0.



df.to_csv('output.csv', index=False)
