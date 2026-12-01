import numpy as np

rng = np.random.default_rng(seed=0)

header = ['Productivity', 'Teamwork', 'Quality', 'Punctuality']

employees = np.array([
    'Messi',
    'Ronaldo',
    'Hakimi',
    'Pedri',
    'Vini Jr',
    'Neymar',
    'Ramos',
    'Brahim',
    'Mbappe',
    'Yamal'
])

scores = rng.integers(low=3, high=10, size=(10, 4))
print(scores)

# Normal averages
normal_avg = np.mean(scores, axis=1)

normal_avg_index = np.argsort(normal_avg)[::-1]

print("---------------- Normal Ranking ----------------")
for row in normal_avg_index:
    print(f"{employees[row]} : {normal_avg[row]}")
print("--------------------------------------------------")

# Weighted Averages
weights = np.array([0.4, 0.2, 0.3, 0.2])

weighted_avg = scores @ weights

weighted_avg_index = np.argsort(weighted_avg)[::-1]

print("---------------- Weighted Ranking ----------------")
for row in weighted_avg_index:
    print(f"{employees[row]} : {weighted_avg[row]}")
print("--------------------------------------------------")

print(f"Best employee: {employees[np.argmax(weighted_avg)]}")
print(f"Worst employee: {employees[np.argmin(weighted_avg)]}")

# Convert "rank -> employee index"
# into "employee index -> rank"

normal_rank = np.empty(10, dtype=int)
normal_rank[normal_avg_index] = np.arange(1, 11)

weighted_rank = np.empty(10, dtype=int)
weighted_rank[weighted_avg_index] = np.arange(1, 11)


# Build comparison array
comparison = np.empty((10, 3), dtype=int)

comparison[:, 0] = normal_rank
comparison[:, 1] = weighted_rank
comparison[:, 2] = normal_rank - weighted_rank


print("Normal Rank | Weighted Rank | Change")
print(comparison)

print("-------------- Ranking Comparison --------------")

for i in range(len(employees)):
    print(
        f"{employees[i]}: "
        f"Normal={comparison[i, 0]}, "
        f"Weighted={comparison[i, 1]}, "
        f"Change={comparison[i, 2]}"
    )

print("------------------------------------------------")


significant_mask = np.abs(comparison[:, 2]) >= 2

print("Employees with significant ranking changes:")
print(employees[significant_mask])
