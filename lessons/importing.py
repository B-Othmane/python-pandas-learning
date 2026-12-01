import pandas as pd

df = pd.read_csv("penguins.csv")
df = pd.read_json("data.json")

# Print whole df
print(df.to_string())
