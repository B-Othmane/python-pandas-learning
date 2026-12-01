import pandas as pd

customers = pd.read_csv("Customers.csv")
books = pd.read_csv("Books.csv")
orders = pd.read_csv("Orders.csv")

customers_infos = customers[["Customer_ID", "Name", "City"]]
books_infos = books[["Book_ID", "Title", "Genre", "Price"]]

df = orders.merge(
    customers_infos,
    on="Customer_ID",
    how="left"
)

df = df.merge(
    books_infos,
    on="Book_ID",
    how="left"
)

customer_spend = df.groupby("Customer_ID")["Total_Amount"].sum()
print(f"Highest spending customer is '{df[df['Customer_ID'] == customer_spend.idxmax()]["Name"].iloc[0]}' with total of ${customer_spend.max()}")

customer_qt = df.groupby("Customer_ID")["Quantity"].sum()
print(f"Customer who has purchased the most units is '{df[df['Customer_ID'] == customer_qt.idxmax()]["Name"].iloc[0]}' with total of {customer_qt.max()} units.")

book_revenue = df.groupby("Book_ID")["Total_Amount"].sum()
print(f"Book generating the most revenu is '{df[df['Book_ID'] == book_revenue.idxmax()]["Title"].iloc[0]}' with total of ${book_revenue.max()}")

book_units = df.groupby("Book_ID")["Quantity"].sum()
print(f"Highest selling book is '{df[df['Book_ID'] == book_units.idxmax()]["Title"].iloc[0]}' with total of {book_units.max()} units.")

genre_revenue = df.groupby("Genre")["Total_Amount"].sum()
print(f"Genre generating the most revenue is '{genre_revenue.idxmax()}' with a total of ${genre_revenue.max()}")

genre_units = df.groupby("Genre")["Quantity"].sum()
print(f"Highest selling genre is '{genre_units.idxmax()}' with a total of {genre_units.max()} units.")

city_revenue = df.groupby("City")["Total_Amount"].sum()
print(f"City generating most revenue is '{city_revenue.idxmax()}' with a total of ${city_revenue.max()}")

city_units = df.groupby("City")["Quantity"].sum()
print(f"City buying the most books is '{city_units.idxmax()}' with a total of {city_units.max()} units.")

customer_avg_spend = df.groupby("Customer_ID")["Total_Amount"].sum()
print(f"Average spending per purchasing customer: ${customer_avg_spend.mean():.2f}")
#----------------------------------------------------------------------------------

missing_customers = customers[
    customers["Customer_ID"].isin(df["Customer_ID"]) == False
]
print(f"Customers who hasn't purchased anything: {customers["Customer_ID"].nunique() - df["Customer_ID"].nunique()}")
print(missing_customers["Name"])

#----------------------------------------------------------------------------------

books_not_sold = books[
    books["Book_ID"].isin(df["Book_ID"]) == False
]
print(f"Books never sold: {len(books_not_sold)}")
print(books_not_sold["Title"])

#----------------------------------------------------------------------------------

df["Revenue"] = df["Price"] * df["Quantity"]


df.to_csv('output.csv', index=False)
