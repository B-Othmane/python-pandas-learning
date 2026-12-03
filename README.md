# Python, NumPy, and pandas learning projects

**English** | [Français](README.fr.md)

Python data practice by **Othmane Bouhddar**. Start with the retail pipeline for data cleaning and relational validation, then try the Student Performance Analyzer for descriptive statistics with NumPy. The lessons and exercises show the progression toward both milestones.

## Run the retail pipeline

Tested with Python 3.13. From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python retail_pipeline/run_demo.py
```

The demo reads five fictional input tables: customers, products, orders, order items, and payments. Each run creates its own folder under `demo_output/`. It normalizes columns, removes exact duplicates, records conflicting IDs for review, validates primary and foreign keys, and joins trusted tables at the **order-item** level. Payments remain a separate trusted table because an order can have multiple payments.

| Output | What to inspect |
| --- | --- |
| `analytics.csv` | One row per accepted item, with item revenue, gross profit, and selling-versus-catalog price differences |
| `quality_summary.json` | Counts for the final table and each class of rejection |
| `rejected_data/` | Missing required IDs and unresolved duplicate-ID groups |
| `rejected/relationships/` | Foreign-key failures, with reasons |
| `trusted_data/` | Validated relational tables, including payments |

For example, demo item `I005` is excluded because its product `P099` does not exist in the trusted products table. Order `O001` has two accepted payments, while its two order items still appear exactly once each in the analytics export.

A default demo run yields **3 analytical rows**, **4 rows rejected for missing IDs**, **2 conflicting rows**, and **6 relationship rejections** across the input tables.

Pass `--interactive` to review conflicts at the terminal. The fictional data contains one conflicting customer city for `C003`; choose `Rabat` or `Fes` to see how resolving it allows that customer’s order and item into the trusted outputs. The default run records both conflicting rows for review without choosing a value.

The portfolio copy packages the original per-table scripts behind one demo command and corrects the derived metric formulas. The demo uses fictional records.

To reproduce the pipeline on the [full synthetic RetailPulse dataset](retail_pipeline/data/), run `python retail_pipeline/run_demo.py --data-dir retail_pipeline/data`. See the [original source note](retail_pipeline/data/SOURCE_NOTE.md) for field definitions and the deliberately planted data-quality issues.

## Run the Student Performance Analyzer

After installing the requirements above, initialize the fictional records and open the terminal app.

```bash
python student_analyzer/setup_demo.py
python student_analyzer/app.py
```

The analyzer supports weighted grades, ranking, percentiles, IQR outlier detection, z-scores, correlations, and missing-data reports. The example contains six fictional students and two missing grades. Try **Dataset Overview** in the menu, then use **Export Analysis Report** to generate a CSV under `student_analyzer/exports/`. The demo setup preserves existing data by requiring a fresh local data folder.

## Learning exercises

- [practice/python/](practice/python/) contains Python fundamentals, classes, and small terminal exercises.
- [practice/numpy/](practice/numpy/) covers arrays, broadcasting, filtering, missing values, and descriptive statistics.
- [lessons/](lessons/) and [exercices/](exercices/) contain the pandas lessons and multi-table practice.
- [matplotlib/](matplotlib/) contains plotting practice and can be run with the dependencies above.

The data-backed exercises include their inputs next to the scripts. Run a script from its own folder when it uses relative filenames. For example, run `cd exercices/Exercice5` and then `python main.py`.

- The penguin measurements are from [Palmer Penguins](https://allisonhorst.github.io/palmerpenguins/), released under CC0. The product-filtering lesson uses a small fictional sample.
- Exercise 4 includes the synthetic streaming dataset and its [source note](exercices/Exercice4/DATA_SOURCE.md).
- Exercise 5 preserves the book and order tables and replaces customer names with labels. The customer table omits email and phone fields.
- Exercise 6 uses a fictional delivery workbook with the columns the script needs.
- For exercise 7, run `clean_products.py`, `clean_stores.py` and `clean_transactions.py` before `combine.py` and `main.py`.
