"""
PANDAS merge() — MINI LESSON / GUIDE / CHEATSHEET
==================================================

Goal:
    Learn how to combine multiple DataFrames using shared key columns.

Files used in this lesson:
    customers.csv
    orders.csv
    products.csv
    employees.csv
    departments.csv

CORE IDEA
---------
A merge means:

    "For each row in one table, find matching row(s) in another table
     using a key, then combine their columns."

Example relationship:

    customers.csv
        customer_id
             |
             v
        orders.csv

If customer_id = 101 appears in both tables,
pandas can match those rows.
"""

import pandas as pd
from pathlib import Path

# Build paths relative to THIS file.
# This avoids VS Code working-directory problems.
HERE = Path(__file__).resolve().parent

customers = pd.read_csv(HERE / "customers.csv")
orders = pd.read_csv(HERE / "orders.csv")
products = pd.read_csv(HERE / "products.csv")
employees = pd.read_csv(HERE / "employees.csv")
departments = pd.read_csv(HERE / "departments.csv")


# ==========================================================================
# 1. BASIC MERGE
# ==========================================================================

"""
General syntax:

    result = left_df.merge(
        right_df,
        on="key_column"
    )

Example:

    customers.merge(orders, on="customer_id")

Meaning:

    Match rows where customer_id is the same in both DataFrames.

Beginner rule:
    BE EXPLICIT about the key with on=.
"""

basic_merge = customers.merge(
    orders,
    on="customer_id"
)

print("\n--- BASIC MERGE ---")
print(basic_merge)


# ==========================================================================
# 2. DOES merge() AUTO-DETECT THE JOIN COLUMN?
# ==========================================================================

"""
Sometimes, yes.

If you write:

    customers.merge(orders)

pandas looks for column names that exist in BOTH DataFrames
and uses those common names as merge keys.

That can be risky.

Example:
If both tables contained:

    customer_id
    city

pandas could try to match on BOTH columns.

So prefer:

    customers.merge(orders, on="customer_id")

instead of relying on pandas to guess.
"""


# ==========================================================================
# 3. INNER / LEFT / RIGHT / OUTER
# ==========================================================================

"""
how="inner"
    Keep only matching keys from both tables.

how="left"
    Keep every row from the LEFT table.
    Add right-side data where a match exists.
    Missing matches become NaN.

how="right"
    Keep every row from the RIGHT table.

how="outer"
    Keep everything from both tables.


Think of:

LEFT keys:
    A B C D

RIGHT keys:
      B C D E

INNER:
      B C D

LEFT:
    A B C D

OUTER:
    A B C D E
"""

inner_example = customers.merge(
    orders,
    on="customer_id",
    how="inner"
)

left_example = customers.merge(
    orders,
    on="customer_id",
    how="left"
)

outer_example = customers.merge(
    orders,
    on="customer_id",
    how="outer"
)

print("\n--- INNER ---")
print(inner_example)

print("\n--- LEFT ---")
print(left_example)

print("\n--- OUTER ---")
print(outer_example)


# ==========================================================================
# 4. WHICH TABLE IS LEFT / RIGHT?
# ==========================================================================

"""
This:

    customers.merge(orders, ...)

means:

    LEFT  = customers
    RIGHT = orders

This:

    orders.merge(customers, ...)

means:

    LEFT  = orders
    RIGHT = customers

This matters especially with how="left" and how="right".
"""


# ==========================================================================
# 5. CHOOSE SPECIFIC COLUMNS TO BRING INTO THE MERGE
# ==========================================================================

"""
Yes — you can choose which columns you want.

Suppose customers contains:

    customer_id
    name
    city
    country

but you only need:

    customer_id
    name

Select those columns first, then merge.
"""

customer_info = customers[
    ["customer_id", "name"]
]

orders_with_names = orders.merge(
    customer_info,
    on="customer_id",
    how="left"
)

print("\n--- ONLY SELECTED COLUMNS ---")
print(orders_with_names)


# ==========================================================================
# 6. FILTER ROWS BEFORE MERGING
# ==========================================================================

"""
Yes — you can also choose rows BEFORE a merge.

Selecting columns:
    df[["col1", "col2"]]

Filtering rows:
    df[df["amount"] >= 150]

Then merge the filtered DataFrame.
"""

large_orders = orders[
    orders["amount"] >= 150
]

large_orders_with_customers = large_orders.merge(
    customers,
    on="customer_id",
    how="left"
)

print("\n--- FILTER ROWS BEFORE MERGE ---")
print(large_orders_with_customers)


# ==========================================================================
# 7. ONE-TO-MANY RELATIONSHIP
# ==========================================================================

"""
A key does NOT always appear once in both tables.

customers:
    one row per customer_id

orders:
    one customer_id can appear many times

Example:

customers:
    101 | Amine

orders:
    5001 | 101 | 250
    5003 | 101 | 80

After merge:

    5001 | 101 | 250 | Amine
    5003 | 101 | 80  | Amine

That is NORMAL.

This relationship is:

    ONE customer -> MANY orders
"""


# ==========================================================================
# 8. MERGING MORE THAN TWO TABLES
# ==========================================================================

"""
You can merge step by step.

Example relationships:

    orders
      |
      | customer_id
      v
    customers

and:

    orders
      |
      | product_id
      v
    products

First:
    orders + customers

Then:
    result + products
"""

order_details = (
    orders
    .merge(
        customers[["customer_id", "name", "city"]],
        on="customer_id",
        how="left"
    )
    .merge(
        products[["product_id", "product_name", "category"]],
        on="product_id",
        how="left"
    )
)

print("\n--- MULTIPLE MERGES ---")
print(order_details)


# ==========================================================================
# 9. DIFFERENT KEY COLUMN NAMES
# ==========================================================================

"""
Sometimes the relationship exists, but the column names differ.

employees.csv:
    dept_code

departments.csv:
    department_code

Use:

    left_on="dept_code"
    right_on="department_code"
"""

employee_details = employees.merge(
    departments,
    left_on="dept_code",
    right_on="department_code",
    how="left"
)

print("\n--- DIFFERENT KEY NAMES ---")
print(employee_details)


# ==========================================================================
# 10. DUPLICATE COLUMN NAMES + suffixes=
# ==========================================================================

"""
If both DataFrames contain a non-key column with the same name,
pandas may create:

    city_x
    city_y

You can make the names clearer:

    df1.merge(
        df2,
        on="id",
        suffixes=("_customer", "_store")
    )
"""


# ==========================================================================
# 11. CHECK YOUR MERGE
# ==========================================================================

"""
Never assume a merge worked correctly.

Check:

    1. row count before
    2. row count after
    3. new missing values
    4. unexpected duplicates
    5. a few IDs manually
"""

print("\n--- ROW COUNTS ---")
print("orders rows:", len(orders))
print("order_details rows:", len(order_details))

print("\n--- MISSING VALUES AFTER MERGE ---")
print(order_details.isna().sum())


# ==========================================================================
# 12. indicator=True
# ==========================================================================

"""
indicator=True adds a column called:

    _merge

Possible values:

    both
        matched in both tables

    left_only
        existed only in the left table

    right_only
        existed only in the right table

This is very useful for spotting unmatched IDs.
"""

merge_check = orders.merge(
    customers,
    on="customer_id",
    how="left",
    indicator=True
)

print("\n--- MERGE INDICATOR ---")
print(
    merge_check[
        ["order_id", "customer_id", "_merge"]
    ]
)


# ==========================================================================
# 13. validate=
# ==========================================================================

"""
Suppose you expect:

    orders:
        many rows can share customer_id

    customers:
        customer_id should appear once

Then the relationship from orders -> customers is:

    many-to-one

You can make pandas verify that assumption:

    validate="many_to_one"

If the relationship is not what you expected,
pandas raises an error.

Useful values:

    "one_to_one"
    "one_to_many"
    "many_to_one"
    "many_to_many"
"""

safe_merge = orders.merge(
    customers,
    on="customer_id",
    how="left",
    validate="many_to_one"
)

print("\n--- VALIDATED MERGE ---")
print(safe_merge)


# ==========================================================================
# 14. WHY ROW COUNTS CAN EXPLODE
# ==========================================================================

"""
Suppose BOTH tables have duplicate copies of the same key.

LEFT:

    id | value
    1  | A
    1  | B

RIGHT:

    id | info
    1  | X
    1  | Y

Merge result:

    1 | A | X
    1 | A | Y
    1 | B | X
    1 | B | Y

2 matching left rows x 2 matching right rows = 4 rows.

This is a MANY-TO-MANY merge.

Sometimes correct.
Sometimes a data problem.

Always ask:

    What does ONE ROW represent in each table?
"""


# ==========================================================================
# 15. merge() VS concat()
# ==========================================================================

"""
merge()
-------
Use when tables are related through a KEY.

Example:
    orders + customers using customer_id


concat()
--------
Use when you want to STACK DataFrames.

Example:

January:
    row1
    row2

February:
    row3
    row4

concat:
    row1
    row2
    row3
    row4


Memory trick:

    MERGE  = combine by relationship / key
    CONCAT = stack tables
"""


# ==========================================================================
# 16. MINI CHEATSHEET
# ==========================================================================

"""
BASIC
-----

    result = df1.merge(
        df2,
        on="id"
    )


CHOOSE JOIN TYPE
----------------

    result = df1.merge(
        df2,
        on="id",
        how="left"
    )


DIFFERENT KEY NAMES
-------------------

    result = df1.merge(
        df2,
        left_on="user_code",
        right_on="customer_code"
    )


ONLY BRING SPECIFIC COLUMNS
---------------------------

    small_df2 = df2[
        ["id", "name", "category"]
    ]

    result = df1.merge(
        small_df2,
        on="id"
    )


FILTER ROWS FIRST
-----------------

    filtered = df1[
        df1["amount"] > 100
    ]

    result = filtered.merge(
        df2,
        on="id"
    )


CHECK MATCHES
-------------

    result = df1.merge(
        df2,
        on="id",
        how="left",
        indicator=True
    )


VALIDATE RELATIONSHIP
---------------------

    result = df1.merge(
        df2,
        on="id",
        how="left",
        validate="many_to_one"
    )


MULTIPLE TABLES
---------------

    result = (
        df1
        .merge(df2, on="id1", how="left")
        .merge(df3, on="id2", how="left")
    )
"""


# ==========================================================================
# 17. MENTAL CHECKLIST BEFORE EVERY MERGE
# ==========================================================================

"""
Ask yourself:

1. What does one row represent in the LEFT table?

2. What does one row represent in the RIGHT table?

3. Which column connects them?

4. Is the key unique in either table?

5. Which table's rows do I want to preserve?

6. Which columns do I actually need from the other table?

7. What row count do I expect after the merge?

8. Did the merge create unexpected NaN values?

9. Did the merge unexpectedly multiply rows?

10. Can I inspect a few IDs manually to confirm it worked?
"""


# ==========================================================================
# 18. PRACTICE TASKS — NO SOLUTIONS
# ==========================================================================

"""
Try these yourself:

1. Combine orders with customer names only.

2. Combine orders with product names and categories.

3. Build one DataFrame containing:
       order_id
       customer name
       city
       product name
       category
       amount

4. Find the order whose customer_id does not exist in customers.csv.

5. Use indicator=True to detect the unmatched order.

6. Try inner vs left merge and compare their row counts.

7. Merge employees with departments even though the key names differ.

8. Duplicate a department code and see what happens to the row count.

9. Then use validate="many_to_one" and observe what pandas tells you.

Main idea to remember:

    Do not only memorize merge syntax.

    Always ask:
        "What does one row represent before and after this merge?"
"""
