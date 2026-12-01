import numpy as np

rng = np.random.default_rng(seed=0)

days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

cities = ['Casablanca',
          'Rabat',
          'Fes',
          'Agadir']

# temps = np.array([[27.5, 28.2, 29.0, 30.1, 28.7, 27.9, 29.3],  # Casablanca
#                  [30.4, 31.2, 32.0, 29.8, 28.5, 30.1, 31.0],  # Rabat
#                  [35.2, 36.5, 34.8, 33.1, 32.4, 35.0, 36.2],  # Fes
#                  [26.8, 27.4, 28.1, 29.0, 27.7, 26.9, 28.3]]) # Agadir

temps = rng.integers(low=25, high=35, size=(4, 7))
print(temps)

# Loops ----------------------------------------------------------------------
city_avg_temps = []
day_avg_temps = []

for city in range(len(cities)):
    city_avg_temps.append(float(round(np.mean(temps[city]), 2)))

print(f"Average temperatures for each city: {city_avg_temps}")


for day in range(len(days)):
    day_avg_temps.append(float(round(np.mean(temps[:, day]), 2)))


print(f"Average temperatures for each day: {day_avg_temps}")

# Axis -----------------------------------------------------------------------

print(f"Average temperatures for each city: {np.mean(temps, axis=1)}")
print(f"Average temperatures for each day: {np.mean(temps, axis=0)}")


print(f"Hottest recorded temperature: {np.max(temps)}")

print(f"Coldest recorded temperature: {np.min(temps)}")

print(f"City with highest average: {cities[np.argmax(city_avg_temps)]}")

print(f"Day with highest average: {days[np.argmax(day_avg_temps)]}")

std_city = []

for city in range(len(cities)):
    std_city.append(float(round(np.std(temps[city]), 2)))

print(f"Standard deviation for each city: {std_city}")
print(f"Standard deviation for each city: {np.std(temps, axis=1)}")
