import numpy as np

sensors = np.array([
    [20.5, 21.0, np.nan, 19.8],
    [22.1, np.nan, 21.7, 20.2],
    [19.9, 20.4, 20.8, 21.0],
    [np.nan, 22.0, 21.3, 20.7]
])

print(f"NaN counter: {np.isnan(sensors).sum()}")


nan_row_mask = np.isnan(sensors).any(axis=1)
print(f"Row containing missing values: {np.where(nan_row_mask)[0]}")

nan_column_mask = np.isnan(sensors).any(axis=0)
print(f"Columns containing missing values: {np.where(nan_column_mask)[0]}")

print(f"Mean for each column: {np.nanmean(sensors, axis=0)}")

print(f"Overall mean: {np.mean(sensors)}")

sensors2 = sensors.copy()

sensors2 = np.where(
    np.isnan(sensors),
    np.nanmean(sensors, axis=0),
    sensors2
)

print(sensors2)
print(sensors)

print(np.isnan(sensors).any())
print(np.isnan(sensors2).any())
