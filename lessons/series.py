import pandas as pd

data1 = [12, 15, 19, 30, 42]

data2 = [12.7, 11.6, 8]

data3 = ["A", "B", "D"]

data4 = [True, False, False]

series1 = pd.Series(data1, index=["a", "b", "c", "d", "e"])
series2 = pd.Series(data2)
series3 = pd.Series(data3)
series4 = pd.Series(data4)

series3.loc[2] = "C"

print(series1[series1 >= 30])
print(series2.iloc[1])
print(series3)
print(series4)

# ------------------------------------------------------------------------------

menu = {"Pizza" : 300,
        "Hotdog" : 150,
        "Burger" : 65}

series5 = pd.Series(menu)

print(series5)

series5.loc["Hotdog"] += 11

print(series5.loc["Hotdog"])

print(series5[series5 > 100])
