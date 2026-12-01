import numpy as np

rng = np.random.default_rng(seed=0)

usernames = np.array([
    'ShadowWolf',
    'NovaKing',
    'PixelHunter',
    'StormX',
    'DarkKnight',
    'BlazePro',
    'FrostByte',
    'IronClaw',
    'GhostRider',
    'SkyAce',
    'Vortex',
    'RapidFox'
])

players_stats = np.empty((12, 4))

header = ['Level', 'Wins', 'Loses', 'Hours played']

players_stats[:, 0] = rng.integers(low=1, high=50, size=12)
players_stats[:, 1] = rng.integers(low=0, high=100, size=12)
players_stats[:, 2] = rng.integers(low=0, high=60, size=12)
players_stats[:, 3] = rng.uniform(low=0, high=500, size=12)

print(players_stats)

mask = (players_stats[:, 0] >= 20)
print(f"Players with level >= 20: {usernames[mask]}")


mask = ((players_stats[:, 1] >= 30) & (players_stats[:, 2] <= 10))
print(f"Players with wins >= 30 and loses <= 10: {usernames[mask]}")


mask = ((players_stats[:, 0] > 40) | (players_stats[:, 3] > 100))
print(f"Players with level > 40 or hours played > 100: {usernames[mask]}")

user_input = -1

while user_input < 0:
    try:
        user_input = int(input("Give minimum wins: "))

        if user_input < 0:
            print("Wins can't be less than 0.")

    except ValueError:
        print("Invalid input")


mask = (players_stats[:, 1] >= user_input)
print(usernames[mask])
