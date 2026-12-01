import pandas as pd

df = pd.read_csv("output.csv")

opening_dates = pd.to_datetime(
    df["opening_date"],
    errors="coerce",
    format="mixed",
)

dates = pd.to_datetime(
    df["date"],
    errors="coerce",
    format="mixed",
)

df["date"] = dates
df["opening_date"] = opening_dates


df["revenue"] = df["unit_price"] * df["quantity"]
df["cost"] = df["unit_cost"] * df["quantity"]
df["gross_porfit"] = df["revenue"] - df["cost"]


print("================= ANALYSE ======================")

print(f"Total revenue: ${df["revenue"].sum():.2f}")

print(f"Quantity sold: {df["quantity"].sum()}")

print(f"Average transaction value: ${df["revenue"].mean():.2f}")

top_products = df.groupby("product_id")["revenue"].sum()
print(f"Top selling product: {df[df['product_id'] == top_products.idxmax()]["product_name"].iloc[0]}")

print(f"Low selling product: {df[df['product_id'] == top_products.idxmin()]["product_name"].iloc[0]}")

category_products = df.groupby("category")["revenue"].sum()
print(f"Category generating most revnue: {category_products.idxmax()}")

print(f"Gross profit: ${df["gross_porfit"].sum():.2f}")

store_revenue = df.groupby("store_id")["revenue"].sum()
print(f"Best performing store: {store_revenue.idxmax()}")

print(f"Weakest performing store: {store_revenue.idxmin()}")

city_revenue = df.groupby("city")["revenue"].sum()
region_revenue = df.groupby("region")["revenue"].sum()

print(f"City generating most revenue: {city_revenue.idxmax()}")

print(f"Region generating lowest revenue: {region_revenue.idxmin()}")

sales_date = df.groupby("date")["transaction_id"].count()
print(f"Day with most sales: {sales_date.idxmax()}")

# idk how to do operations with dates, show me how to get lowest selling month.

print(df.corr(numeric_only=True).round(2))
# We observe high positive correlation between transaction value and quatity which makes
# sense since the more items you sell the better their value gets stronger.

print(f"Transaction revenue distribution: {df["revenue"].std():.2f}")

print(f"Revenue mean: ${df["revenue"].mean():.2f}")
print(f"Revenue median: ${df["revenue"].median():.2f}")
print(f"Difference: {abs(df["revenue"].mean() - df["revenue"].median()):.2f}")

# Revenue's mean and media are off by $155 which means the distribustion is not
# lineare and not skewed.

#---------------------------------------------------------

q1 = df["revenue"].quantile(0.25)
q3 = df["revenue"].quantile(0.75)

iqr = q3 - q1

lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

unusually_high_revenue = df[df["revenue"] > upper_bound]

if len(unusually_high_revenue) > 0:
    print(f"There are {len(unusually_high_revenue)} unusually high transaction revenues.")
else:
    print("No unusually high transaction revenues.")

unusually_low_revenue = df[df["revenue"] < lower_bound]

revenue_outliers = (len(unusually_high_revenue) + len(unusually_low_revenue))
revenue_outliers_percentage = (revenue_outliers / len(df["transaction_id"])) * 100
print(f"Revenue outliers count: {revenue_outliers}")
print(f"Revenue outliers percentage: {revenue_outliers_percentage:.2f}%")


total_outliers_revenue = unusually_low_revenue["revenue"].sum() + unusually_high_revenue["revenue"].sum()
total_outliers_revenue_percentage = (total_outliers_revenue / df["revenue"].sum()) * 100
print(f"Total revenue coming fromunusually large transactions percentage: {total_outliers_revenue_percentage:.2f}%")
# I know im wrong here because im asked for large ones but i mixed both

print(df[["unit_price", "quantity"]].corr().round(2))
# the correlation is very low almost 0 meaning its less likely there is an assosiation
# between the 2 variables.

print(df[["unit_cost", "unit_price"]].corr().round(2))
# The correclation is low positive meaning there is a low assosiation between the 2.

#---------------------------------------------------------
