import numpy as np
import csv
import json
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
os.makedirs(os.path.join(base_dir, "data"), exist_ok=True)
os.makedirs(os.path.join(base_dir, "exports"), exist_ok=True)
data_file = os.path.join(base_dir, "data", "students.csv")
config_file = os.path.join(base_dir, "data", "config.json")
analysis_report_export_file = os.path.join(base_dir, "exports", "analysis_report.csv")
analysis_file = os.path.join(base_dir, "exports", "analysis.csv")


def load_subjects():

    with open(file=config_file, mode="r") as file:
        return json.load(file)["subjects"]

def load_weights():

    with open(file=config_file, mode="r") as file:
        return np.array(json.load(file)["weights"])

def create_data_file():

    subjects = load_subjects()

    fieldnames = ["ID", "Name", *subjects, "Attendance"]

    with open(file=data_file, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(fieldnames)

def read_data():
    with open(data_file, "r", newline="") as file:
        reader = csv.reader(file)
        return list(reader)

def write_data(rows):
    with open(data_file, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

def save_student(student):

    if not os.path.exists(data_file) or os.path.getsize(data_file) == 0:
        create_data_file()

    rows = read_data()

    header = rows[0]

    new_student = np.array(student.to_row(), dtype=object)

    if len(rows) == 1:
        combined_students = new_student.reshape(1, -1)

    else:
        current_students = np.array(rows[1:], dtype=object)

        combined_students = np.vstack((current_students, new_student))

    write_data([header] + combined_students.tolist())

def load_ids():
    try:
        rows = read_data()

        rows = rows[1:]

        return [row[0] for row in rows]

    except FileNotFoundError:
        print("File not found!")

def load_names():
    try:
        rows = read_data()

        rows = rows[1:]

        return [row[1] for row in rows]

    except FileNotFoundError:
        print("File not found!")

def load_grades():
    try:
        rows = read_data()[1:]
    except FileNotFoundError:
        rows = []
    if not rows:
        return np.empty((0, len(load_subjects())), dtype=float)
    return np.array([row[2:-1] for row in rows], dtype=float)

def load_attendances():

    try:
        rows = read_data()

        rows = rows[1:]

        return np.array([row[-1] for row in rows], dtype=float)


    except FileNotFoundError:
        print("File not found!")

def insert_names(names):
    try:
        rows = read_data()

        for i in range(len(names)):
            rows[i + 1][1] = names[i]

        write_data(rows)

    except FileNotFoundError:
        print("File not found!")

def insert_grades(grades):
    try:
        rows = read_data()

        for i in range(len(grades)):
            rows[i + 1][2: -1] = grades[i]

        write_data(rows)

    except FileNotFoundError:
        print("File not found!")

def insert_attendances(attedences):
        try:
            rows = read_data()

            for i in range(len(attedences)):
                rows[i + 1][-1] = attedences[i]

            write_data(rows)

        except FileNotFoundError:
            print("File not found!")

def delete_student(student_id):

    try:
        rows = read_data()

        ids = [row[0] for row in rows[1:]]

        student_id = str(student_id)

        if student_id not in ids:
            print("Student ID not found!")
            return

        student_index = ids.index(student_id)

        del rows[student_index + 1]

        write_data(rows)

        print("Deleted successfully!")

    except FileNotFoundError:
        print("File not found!")
