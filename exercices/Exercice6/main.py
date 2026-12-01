import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("data.xlsx")

df = df[["Order ID", "res_id", "name", "city", "Delivery Time (mins)", "Delivery Distance (km)", "Rating", "Order Date", "Order Amount (INR)", "Tip Amount (INR)"]]

df["Order Value"] = df["Order Amount (INR)"] + df["Tip Amount (INR)"]

# Normalization:--------------------------

text_columns = [
    "name",
    "city",
]

for column in text_columns:
    df[column] = df[column].astype("string")
    df[column] = df[column].str.strip()
    df[column] = df[column].replace("", pd.NA)
    df[column] = df[column].str.title()


# Cleaning

duplicates = df[df.duplicated(keep=False)]

df = df.drop_duplicates().copy()


# Dataset infos
print(df.info())
print("=================================")
print(df.isna().sum())
print("=================================")
print(df.duplicated().sum())
print("=================================")
print(df.describe().round(2))
print("=================================")
print(df.shape)

# Stats

columns = [
    "Order Value",
    "Delivery Time (mins)",
    "Delivery Distance (km)",
    "Rating"
]

print("Means: ")
print(df[columns].mean().round(2))
print("=================================")

print("Medians: ")
print(df[columns].median().round(2))
print("=================================")

q1 = df[columns].quantile(0.25)
q3 = df[columns].quantile(0.75)

iqr = q3 - q1

print("IQR: ")
print(iqr.round(2))
print("=================================")

print("Percentiles: ")
print(df[columns].quantile([0.25, 0.50, 0.75, 0.90, 0.95]).round(2))

print("=================================")

correlations = df[columns].corr()

print("Correlations: ")
print(correlations.round(2))

print("=================================")

print(f"Cost of typical order: ${df["Order Amount (INR)"].median()}")


mean_median_order_value_difference = abs(df["Order Amount (INR)"].mean() - df["Order Amount (INR)"].median())
if mean_median_order_value_difference == 0:
    print("The order value mean and difference ae equal.")
else:
    print(f"Difference between order value's mean and median is: {mean_median_order_value_difference:.2f}")

# The distribution is reasonably balanced.

print(f"Typical delivery time: {df["Delivery Time (mins)"].median()} mins")

delivery_time_city = df.groupby("city")["Delivery Time (mins)"].median()
print(f"City withe the highest delivery time median: {delivery_time_city.idxmax()}")

delivery_time_res = df.groupby("res_id")["Delivery Time (mins)"].std()
print(f"Restaurant with most variable delivery time: {df[df['res_id'] == delivery_time_res.idxmax()]["name"].iloc[0]}")

#---------------------------------------------------------
q1 = df["Delivery Time (mins)"].quantile(0.25)
q3 = df["Delivery Time (mins)"].quantile(0.75)

iqr = q3 - q1

lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

unusually_slow_deliveries = df[df["Delivery Time (mins)"] > upper_bound]
if len(unusually_slow_deliveries) > 0:
    print("There are unusually slow deliveries.")
else:
    print("No unusually slow deliveries.")


#---------------------------------------------------------
q1 = df["Order Value"].quantile(0.25)
q3 = df["Order Value"].quantile(0.75)

iqr = q3 - q1

lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

unusually_high_order_values = df[df["Order Value"] > upper_bound]
if len(unusually_high_order_values) > 0:
    print("There are unusually high order values.")
else:
    print("No unusually high order values.")

#---------------------------------------------------------


distance_time_corr = df[["Delivery Time (mins)", "Delivery Distance (km)"]].corr()
print(distance_time_corr.round(2))

# Correlation = -0.01 almost 0 meaning no relation between the 2 variables,
# they do not affect each others. (which is weird, they should be related logically...)

value_time_corr = df[["Delivery Time (mins)", "Order Value"]].corr()
print(value_time_corr.round(2))

# Same for order value and delivery time.

rating_time_corr = df[["Rating", "Delivery Time (mins)"]].corr()
print(rating_time_corr.round(2))

# This one is a 0, no relation at all.

# Visualization -----------------------------------------------------------------------

# Histogram of order values:
plt.hist(df["Order Value"], bins=30)

plt.title("Distribution of Order Value")
plt.xlabel("Order Value (INR)")
plt.ylabel("Number of Orders")

plt.show()

# Box plot of delivery time:
plt.boxplot(df["Delivery Time (mins)"])

plt.title("Delivery Time Distribution")
plt.ylabel("Delivery Time (minutes)")

plt.show()

# Scatter plot of distance vs delivery time:
plt.scatter(
    df["Delivery Distance (km)"],
    df["Delivery Time (mins)"]
)

plt.title("Delivery Distance vs Delivery Time")
plt.xlabel("Delivery Distance (km)")
plt.ylabel("Delivery Time (minutes)")

plt.show()
