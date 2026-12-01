import pandas as pd

df = pd.read_csv("penguins.csv")
# df = pd.read_csv("penguins.csv", index_col="column_name")

# SELECTION BY COLUMN -------------------------------------
print(df["species"].to_string())
print(df[["bill_length_mm", "flipper_length_mm"]].to_string())

# SELECTION BY ROW ----------------------------------------
print(df.loc[12: 20, ["bill_length_mm", "flipper_length_mm"]])
