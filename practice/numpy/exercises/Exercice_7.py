import numpy as np

squad_a = np.array([
    'Messi',
    'Iniesta',
    'Xavi',
    'Neymar',
    'Pedri'
])

squad_b = np.array([
    'Ronaldo',
    'Ramos',
    'Kroos',
    'Vini Jr'
])

header = ['Goals', 'Assists', 'Matches', 'Total Contributions']

array_a = np.array([
    [28, 18, 35],  # Messi
    [8, 14, 32],   # Iniesta
    [6, 17, 34],   # Xavi
    [24, 16, 33],  # Neymar
    [7, 11, 30]    # Pedri
])

array_b = np.array([
    [32, 9, 36],   # Ronaldo
    [9, 4, 34],    # Ramos
    [6, 15, 35],   # Kroos
    [21, 14, 33]   # Vini Jr
])

stats = np.vstack((array_a, array_b))
players = np.concatenate((squad_a, squad_b))
print(players)
print(stats)

array = np.full((stats.shape[0], 1), np.nan)
print(array)

print(stats.shape)
print(array.shape)

full_stats = np.hstack((stats, array))

full_stats[:, 3] = full_stats[:, 0] + full_stats[:, 1]
print(full_stats)

print(f"Best player: {players[np.argmax(full_stats[:, 3])]}")

order = full_stats[:, 3].argsort()[::-1]
sorted_full_stats = full_stats[order]
sorted_players = players[order]

print(sorted_players)
print(sorted_full_stats)
