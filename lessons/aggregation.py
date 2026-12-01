import pandas as pd

df = pd.read_csv("pokemons.csv")

# WHOLE DataFrame ------------------------------------------------
print(df.mean(numeric_only=True))

print(df.sum(numeric_only=True))

print(df.min(numeric_only=True)) # / df.max()

print(df.count())

# SINGLE COLUMN ------------------------------------------------
print(df["Height"].mean())

print(df["Height"].sum())

print(df["Height"].min()) # / df.max()

print(df["Height"].count())

# GROUPES -------------------------------------------------------
group = df.groupby("Type1")

print(group["Height"].mean())
print(group["Height"].sum())
print(group["Height"].min())
print(group["Height"].count())
