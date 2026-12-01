import pandas as pd

data = {"Name": ["Spongebob", "Patrick", "Squidward"],
        "Age": [30, 35, 50]}

df = pd.DataFrame(data, index=["Employee 1", "Employee 2", "Employee 3"])

print(df)

print("----------------------")

print(df.loc["Employee 2"])

# Add new column -----------------------------------------------

df["Job"] = ["Cook", "N/A", "Cashier"]

print(df)

# Add new row ---------------------------------------------------

new_row = pd.DataFrame([{"Name" : "Sandy", "Age" : 25, "Job" : "Engineer"},
                        {"Name" : "Bob", "Age" : 49, "Job" : "Manager"}],
                       index=["Employee 4", "Employee 5"])

df = pd.concat([df, new_row])

print(df)
