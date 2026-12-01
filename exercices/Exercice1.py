import pandas as pd

products = {
    "Product": [
        "Laptop",
        "Mouse",
        "Keyboard",
        "Monitor",
        "Headphones",
        "Webcam",
        "USB Cable",
        "Desk Lamp",
        "External SSD",
        "Microphone"
    ],
    "Category": [
        "Computers",
        "Accessories",
        "Accessories",
        "Displays",
        "Audio",
        "Accessories",
        "Accessories",
        "Office",
        "Storage",
        "Audio"
    ],
    "Price": [
        899.99,
        24.99,
        49.99,
        229.99,
        79.99,
        59.99,
        12.99,
        34.99,
        119.99,
        89.99
    ],
    "Stock": [
        15,
        120,
        75,
        30,
        45,
        25,
        200,
        60,
        35,
        20
    ],
    "Supplier": [
        "TechSource",
        "GearHub",
        "GearHub",
        "DisplayWorld",
        "SoundPro",
        "TechSource",
        "CableWorks",
        "OfficePlus",
        "DataStore",
        "SoundPro"
    ]
}

df = pd.DataFrame(products)


print("==================================================")
print(f"Shape: {df.shape}")
print("==================================================")
print(f"Column names: {df.columns}")
print("==================================================")
print(f"Index: {df.index}")
print("==================================================")
print(f"Data types: {df.dtypes}")
print("==================================================")
print(f"First rows: {df.head()}")
print("==================================================")
print(f"Last rows: {df.tail()}")
print("==================================================")
print(df["Product"].to_string())
print("==================================================")
print(df[["Product", "Price",  "Stock"]].to_string())
print("==================================================")
print(df.loc[6])
print("==================================================")
print(df.iloc[4:8])
print("==================================================")
print(df[df["Price"] >= 70])
print("==================================================")
print(df[df["Stock"] <= 30])
print("==================================================")
print(df[df["Category"] == "Audio"])
print("==================================================")
print(df.sort_values(by="Price"))
print("==================================================")
print(df.sort_values(by="Stock"))
print("==================================================")
df["Inventory Value"] = df["Price"] * df["Stock"]
print(df)
print("==================================================")
print(df[df["Inventory Value"] == df["Inventory Value"].max()])
print("==================================================")
print(df[df["Inventory Value"] == df["Inventory Value"].min()])
