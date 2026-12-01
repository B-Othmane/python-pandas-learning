import pandas as pd

employees = {
    "Employee": [
        "Lionel Messi",
        "Cristiano Ronaldo",
        "Kylian Mbappe",
        "Erling Haaland",
        "Kevin De Bruyne",
        "Mohamed Salah",
        "Jude Bellingham",
        "Vinicius Junior",
        "Rodri",
        "Harry Kane",
        "Bukayo Saka",
        "Pedri",
        "Lamine Yamal",
        "Virgil van Dijk",
        "Antoine Griezmann",
        "Robert Lewandowski",
        "Achraf Hakimi",
        "Luka Modric",
        "Bernardo Silva",
        "Thibaut Courtois"
    ],

    "Department": [
        "Engineering",
        "Sales",
        "Marketing",
        "Engineering",
        "Finance",
        "Sales",
        "Engineering",
        "Marketing",
        "Finance",
        "Management",
        "Marketing",
        "Engineering",
        "Marketing",
        "Operations",
        "Sales",
        "Management",
        "Operations",
        "Finance",
        "Engineering",
        "Operations"
    ],

    "Age": [
        38, 41, 27, 26, 35,
        34, 23, 26, 30, 33,
        25, 23, 19, 35, 35,
        38, 27, 41, 32, 34
    ],

    "Salary": [
        95000, 105000, 88000, 92000, 98000,
        85000, 72000, 78000, 90000, 110000,
        70000, 68000, 60000, 94000, 87000,
        108000, 76000, 99000, 91000, 96000
    ],

    "Performance_Score": [
        9.5, 9.3, 9.0, 9.2, 8.8,
        8.9, 9.1, 8.7, 8.9, 9.0,
        8.5, 8.3, 8.8, 8.6, 8.4,
        8.7, 8.5, 8.8, 8.6, 8.9
    ],

    "Years_At_Company": [
        12, 10, 4, 5, 9,
        8, 2, 4, 6, 7,
        3, 3, 1, 10, 8,
        11, 5, 13, 7, 9
    ]
}

df = pd.DataFrame(employees)

print(df)
print("=================================================================================")
print(df[df["Performance_Score"] >= 9])
print("=================================================================================")
print(df[df["Salary"] > 100000])
print("=================================================================================")
print(df[df["Department"] == "Sales"])
print("=================================================================================")
print(df[(df["Performance_Score"] >= 8) & (df["Years_At_Company"] >=3)])
print("=================================================================================")
print(df[(df["Salary"] > 100000) | (df["Performance_Score"] >9)])
print("=================================================================================")
hypothetical_salary = df["Salary"] + df["Salary"] * 0.05
print(hypothetical_salary)
print("=================================================================================")
df["Performance_Category"] = "Average"

df.loc[df["Performance_Score"] <= 8.5, "Performance_Category"] = "Low"
df.loc[df["Performance_Score"] >= 9, "Performance_Category"] = "High"

print(df)
print("=================================================================================")
print(df.sort_values(by="Performance_Score", ascending=False))
print("=================================================================================")
print(df[df["Salary"] == df["Salary"].max()])
print("=================================================================================")
print(df[df["Salary"] == df["Salary"].min()])
print("=================================================================================")
group = df.groupby("Department")
print(group["Salary"].mean())
print("=================================================================================")
print(group["Performance_Score"].mean())
print("=================================================================================")
print(group["Employee"].count())
