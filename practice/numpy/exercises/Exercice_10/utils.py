import numpy as np

header = ['Steps', 'Sleep Hours', 'Workout Minutes', 'Resting Heart Rate']

names = np.array([
    'Messi',
    'Ronaldo',
    'Neymar',
    'Mbappe',
    'Haaland',
    'Modric',
    'Hakimi',
    'De Bruyne',
    'Bruno',
    'Vinicius Jr',
    'Lewandowski',
    'Kane',
    'Pedri',
    'Brahim',
    'Griezmann'
])

health_stats = np.array([
    [10250, 7.8, 65, 54],
    [11800, np.nan, 80, 50],
    [8900, 7.2, 55, 58],
    [12500, 8.0, np.nan, 52],
    [13200, 8.4, 85, 49],
    [9600, 7.6, 50, np.nan],
    [11050, 7.9, 70, 53],
    [np.nan, 7.5, 60, 55],
    [12100, 8.2, 78, 51],
    [11600, 7.7, np.nan, 52],
    [10400, 8.0, 68, 54],
    [10900, np.nan, 74, 53],
    [9700, 8.3, 62, 55],
    [10100, 7.9, 66, np.nan],
    [9950, 7.6, 58, 57]
])

# print(names.shape, health_stats.shape)

def main_menu():
    print("""
========== FITNESS DATA ANALYZER ==========
1. Dataset Overview
2. Statistics
3. Filter People
4. Correlations
5. Outliers Analysis
6. Simulation
7. View data
0. Exit
===========================================
""")

def stats_menu():
    print("========== STATS MENU ==========")
    print("1. Numerical stats")
    print("2. Athletes stats")
    print("3. Percentiles")
    print("0. Main Menu")
    print("================================")

def percentiles_menu():
    print("========== PERCENTILES ==========")
    print("1. Steps")
    print("2. Sleep Hours")
    print("3. Workout minutes")
    print("4. Resting Heart Rate")
    print("0. Stats Menu")
    print("=================================")

def filter_menu():
    print("1. Steps")
    print("2. Sleep Hours")
    print("3. Workout Minutes")
    print("4. Resting Heart Rate")

def display_data():
    print(f"{'Name':<15} | {'Steps':>8} | {'Sleep Hours':>11} | {'Workout Min':>11} | {'Resting HR':>10}")
    print("-" * 68)

    for i in range(len(names)):
        print(
            f"{names[i]:<15} | "
            f"{health_stats[i, 0]:>8.0f} | "
            f"{health_stats[i, 1]:>11.1f} | "
            f"{health_stats[i, 2]:>11.0f} | "
            f"{health_stats[i, 3]:>10.0f}"
        )

def overview():

    display_data()

    print(f"Number of athletes: {health_stats.shape[0]}")
    print(f"Number of features: {health_stats.shape[1]}")
    print(f"Array shape: {health_stats.shape}")
    print(f"Number of dimensions: {np.ndim(health_stats)}")
    print(f"Array size: {health_stats.size}")
    print(f"Data type: {health_stats.dtype}")
    print(f"Total number of missing values: {np.isnan(health_stats).sum()}")
    print(f"Features names: {header[0]}, {header[1]}, {header[2]}, {header[3]}")

def num_stats():

    for column in range(len(health_stats[1])):
        print(f"{header[column]}:")

        print(f"Mean: {np.nanmean(health_stats[:, column]):.2f}")

        print(f"Median: {np.nanmedian(health_stats[:, column])}")

        print(f"Min: {np.nanmin(health_stats[:, column])}")

        print(f"Max: {np.nanmax(health_stats[:, column])}")

        print(f"Variance: {np.nanvar(health_stats[:, column]):.2f}")

        print(f"Standard deviation: {np.nanstd(health_stats[:, column]):.2f}")

        print(f"Q1: {np.nanpercentile(health_stats[:, column], 25)}")

        print(f"Q3: {np.nanpercentile(health_stats[:, column], 75)}")

        print("----------------------------------------------")

def athletes_stats():

    print(f"Athlete with most steps: {names[np.nanargmax(health_stats[:, 0])]}")
    print(f"Athlete with fewest steps: {names[np.nanargmin(health_stats[:, 0])]}")

    print(f"Athlete with most workout minutes: {names[np.nanargmax(health_stats[:, 2])]}")

    print(f"Athlete with least sleep: {names[np.nanargmin(health_stats[:, 1])]}")

    print(f"Athlete with lowest Resting HR: {names[np.nanargmin(health_stats[:, 3])]}")

    print(f"Athlete with most Resting HR: {names[np.nanargmax(health_stats[:, 3])]}")

def percentiles(option):

    option -= 1

    print(f"25th percentile of {header[option]} = {np.nanpercentile(health_stats[:, option], 25)}")
    print(f"50th percentile of {header[option]} = {np.nanpercentile(health_stats[:, option], 50)}")
    print(f"75th percentile of {header[option]} = {np.nanpercentile(health_stats[:, option], 75)}")
    print(f"90th percentile of {header[option]} = {np.nanpercentile(health_stats[:, option], 90)}")

def filter (option1, v1, option2, v2):

    option1 -= 1
    option2 -= 1

    mask = ((health_stats[:, option1] >= v1) & (health_stats[:, option2] <= v2))
    print(f"Players with {header[option1]} >= {v1} and {header[option2]} <= {v2}: {names[mask]}")
