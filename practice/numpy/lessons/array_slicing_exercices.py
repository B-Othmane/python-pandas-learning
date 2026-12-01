import numpy as np

students = ["Othmane", "Ali", "Mohammed", "Sara"]

subjects = ["Maths", "Programming", "Networking", "Big Data", "SQL"]

scores = np.array([
    [15, 14, 10, 11.5, 9],
    [12, 15, 16.5, 18, 20],
    [11, 11.5, 20, 19.5, 10],
    [12, 13, 14, 15, 16]
])


# Full array
print("Full score table:")
print(scores)


# First student's scores
print("\nFirst student's scores:")
print(scores[0])


# Last student's scores
print("\nLast student's scores:")
print(scores[-1])


# Third subject for every student
print("\nThird subject for every student:")
print(scores[:, 2])


# First 3 subjects for the first 2 students
print("\nFirst 3 subjects for first 2 students:")
print(scores[:2, :3])


# Bottom-right value
print("\nBottom-right value:")
print(scores[-1, -1])


# Array information
print("\nArray info:")
print("Shape:", scores.shape)
print("Dimensions:", scores.ndim)
print("Size:", scores.size)


# Normal Python output
num_students = scores.shape[0]
num_subjects = scores.shape[1]

print(f"\nThere are {num_students} students and {num_subjects} subjects.")

# Exerice 2:
game_map = np.array([[2, 1, 1, 1, 1, 3],
                     [1, 0, 0, 0, 0, 1],
                     [1, 0, 5, 5, 0, 1],
                     [1, 0, 5, 5, 0, 1],
                     [1, 0, 0, 0, 0, 1],
                     [4, 1, 1, 1, 1, 6]])

print(game_map[0])

print(game_map[-1])

print(game_map[:, 0])

print(game_map[:, -1])

print(game_map[2:4, 2:4])

print(game_map[1:5, 1:5])

print(game_map[0, 0], game_map[0, 5], game_map[5, 0], game_map[5, 5])
