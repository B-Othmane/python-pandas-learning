import pandas as pd

df = pd.read_csv("pokemons.csv")

tall_pokemon = df[df["Height"] >= 2]

heavy_pokemon = df[df["Weight"] > 100]

legendary_pokemon = df[df["Legendary"] == 1] # / == True

water_pokemon = df[(df["Type1"] == "Water") |
                   (df["Type2"] == "Water") ]

fire_fly_pokemon = df[(df["Type1"] == "Fire") &
                      (df["Type2"] == "Flying") ]

print(fire_fly_pokemon)
