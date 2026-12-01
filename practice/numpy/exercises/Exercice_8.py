import numpy as np

rng = np.random.default_rng(seed=0)

scores = rng.integers(low=20, high=90, size=94)
extreme_values = np.array([1, 100, 99, 11, 92, np.nan])

scores = np.concatenate((scores, extreme_values))

print(scores)
print(scores.shape)

print(f"Mean = {np.nanmean(scores):.2f}")

print(f"Median = {np.nanmedian(scores)}")

print(f"Variance = {np.nanvar(scores):.2f}")

print(f"Standard deviation = {np.nanstd(scores):.2f}")

q1 = np.nanpercentile(scores, 25)
q2 = np.nanpercentile(scores, 50)
q3 = np.nanpercentile(scores, 75)

print(f"Q1 = {q1}")
print(f"Q2 = {q2}")
print(f"Q3 = {q3}")

iqr = q3 - q1
print(f"IQR = {iqr}")

print(f"90th percentile = {np.nanpercentile(scores, 90)}")

lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

print(f"Outliers = ({lower_bound}, {upper_bound})")


# 1. Why might mean and median differ?
# Mean gets affected by extreme values while median stays in the middle

# 2. Why isn't an outlier necessarily an error?
#

# 3. Why is standard deviation more interpretable than variance?
#
