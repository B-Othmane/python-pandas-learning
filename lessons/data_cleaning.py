import pandas as pd

df = pd.read_csv("pokemons.csv")

# DROP COLUMNS -------------------------------
df = df.drop(columns=["Height", "No"])

# MISSING DATA -------------------------------
df = df.dropna(subset=["Type2"]) # Drop rows with nan
df = df.fillna({"Type2" : "None"}) # Replace nan with "None"

# FIX INCONSISTENT VALUES ---------------------
df["Type1"] = df["Type1"].replace({"Grass" : "GRASS",
                                   "Fire" : "FIRE",
                                   "Water" : "WATER"}) # Replace "grass" with "GRASS" in "Type1"

# STANDARDIZE TEXT -----------------------------
df["Name"] = df["Name"].str.lower()

# FIX DATATYPES ---------------------------------
df["Legendary"] = df["Legendary"].astype(bool)

# REMOVE DUPES VALUES ---------------------------
df = df.drop_duplicates()

print(df)
