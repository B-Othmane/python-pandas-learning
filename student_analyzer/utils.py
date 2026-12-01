
import json
import numpy as np
import student as s
import inputs as inp
import storage as st
import stats



def main_menu():
    print("""
================= MAIN MENU =================
1. Add student
2. View students
3. Search student (read, update, delete)
4. Dataset overview
5. Subject statistics
6. Student statistics
7. Rankings
8. Filter students
9. Percentile analysis
10. Outlier analysis
11. Z-Score Analysis
12. Attendance Normalization
13. Correlation / covariance analysis
14. Simulate grade changes
15. Export analysis report
16. Missing data analysis
17. Random / reshape / transpose demo
0. Save and exit
=============================================
 """)

def search_menu():
    print("""\x20
1. Update student
2. Delete student
0. Main menu
""")

def update_menu():
    print("""\x20
1. Update name
2. Update grades
3. Update attendance
0. Search menu
""")

def ranking_menu():
    print("""\x20
1. Average score
2. Weighted score
0. Main menu
""")

def filter_menu():
    print("""\x20
1. Average
2. Attendance
3. Selected subject
""")

def outlier_menu():
    print("""
1. Student average score outliers
2. Attendance outliers
0. Main menu
""")

def correlation_menu():
    print("""
1. Attendance & Average grades
2. Subject Correlation Matrix
0. Main menu
""")

def missing_data_menu():
    print("""
1. View missing grade report
2. Create cleaned copy using subject means
0. Main menu
""")


def get_id():
    def read_config():
        with open(st.config_file, "r") as file:
            return json.load(file)

    def write_config(config):
        with open(st.config_file, "w") as file:
            json.dump(config, file, indent=4)

    try:
        config = read_config()

    except (FileNotFoundError, json.JSONDecodeError):
        config = {}

    id_list = config.get("IDs", [])

    next_id = 1

    while next_id in id_list:
        next_id += 1

    id_list.append(next_id)

    config["IDs"] = id_list
    write_config(config)

    return next_id

def add_student():

    name = inp.input_name()

    grades = inp.input_grades()

    attendance = inp.input_attendance()

    id = get_id()

    student = s.Student(id, name, grades, attendance)

    st.save_student(student)

def get_student_index(student_id):

    ids = st.load_ids()

    student_id = str(student_id)

    if student_id in ids:
        return ids.index(student_id)

    return None

def display_infos(student_id):

    student = get_student_index(student_id)

    if student is None:
        print("Student ID not found!")
        return

    ids = st.load_ids()
    subjects = st.load_subjects()
    grades = st.load_grades()
    names = st.load_names()
    attendances = st.load_attendances()

    weighted_averages = stats.load_weighted_averages()
    z_scores = stats.load_student_z_scores()

    print(f"ID: {ids[student]}")
    print(f"Name: {names[student]}")

    for subject in range(len(subjects)):
        print(f"{subjects[subject]}: {grades[student, subject]}")

    print(f"Attendance: {attendances[student]}")

    print(f"Weighted score: {weighted_averages[student]:.2f}")

    print(f"Overall z-score: {z_scores[student]:.2f}")

def view_all_students():

    ids = st.load_ids()

    for student_id in ids:

        display_infos(student_id)

        print("--------------------------------------------------------")

def update_name(student_id):

    student = get_student_index(student_id)

    if student is None:
        print("Student ID not found!")
        return

    names = st.load_names()

    names[student] = inp.input_name()

    st.insert_names(names)

def update_grades(student_id):

    student = get_student_index(student_id)

    if student is None:
        print("Student ID not found!")
        return

    grades = st.load_grades()

    grades[student] = inp.input_grades()

    st.insert_grades(grades)

def update_attendance(student_id):

    student = get_student_index(student_id)

    if student is None:
        print("Student ID not found!")
        return

    attendances = st.load_attendances()

    attendances[student] = inp.input_attendance()

    st.insert_attendances(attendances)

def get_feature_data(feature):

    if feature == 1:

        # Average grade of each student
        return np.nanmean(st.load_grades(), axis=1)

    elif feature == 2:

        # Attendance of each student
        return st.load_attendances()

    elif feature == 3:

        subject = inp.subjects_selection()

        subjects = st.load_subjects()
        grades = st.load_grades()

        subject_index = subjects.index(subject)

        # Grades of every student for selected subject
        return grades[:, subject_index]

def apply_filter(data, operation, value):

    if operation == ">=":
        return data >= value

    elif operation == "<=":
        return data <= value
