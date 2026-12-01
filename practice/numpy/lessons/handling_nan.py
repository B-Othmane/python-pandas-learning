import numpy as np

# Creating array with NaN
scores = np.array([[15, 17, 18],
                   [12, np.nan, 16],
                   [19, 18, np.nan]])

print(scores)

print(np.mean(scores))

print(np.isnan(scores))

print(np.isnan(scores).sum())

print(np.nanmean(scores))

print(np.nanmean(scores, axis=0))
print(np.nanmean(scores, axis=1))

# Replace NaN with any value (0 is this example) :
scores[np.isnan(scores)] = 0

# OR
a = np.array([10, np.nan, 30])
clean = np.nan_to_num(a, nan=0)
print(clean)

# OR
scores = np.array([12, np.nan, 17, np.nan])
clean = np.where(
    np.isnan(scores),
    0,
    scores
)
print(clean)
