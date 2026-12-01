import storage as st
import numpy as np

def input_name():
    while True:
        name = input("Enter student's name: ").capitalize()
        if name.isalpha() == False:
            print("Name can't contain numbers or symbols!")
        else:
            return name

def student_selection():

    students = st.load_names()

    while True:
        name = input("Enter student name: ").capitalize()
        if name not in students:
            print("This student does not exist!")
        else:
            return name

def input_grades():
    subjects = st.load_subjects()
    grades = []

    for subject in subjects:
        while True:

            grade = input(f"Enter {subject} grade (NA if missing): ")
            if grade.upper() == "NA":
                grades.append(np.nan)
                break

            try:
                grade = float(grade)
                if grade > 20 or grade < 0:
                    print("Grades can only be between 0 and 20!")
                else:
                    grades.append(grade)
                    break

            except ValueError:
                print("Please enter a valid number!")

    return grades

def input_attendance():
    attendance = ""
    while True:

        attendance = input("Enter student's attendance (NA if missing): ")
        if attendance.upper() == "NA":
            return np.nan

        try:
            attendance = float(attendance)
            if attendance > 100 or attendance < 0:
                print("Attendance can only be between 0 and 100!")
            else:
                return attendance

        except ValueError:
            print("Please enter a valid number!")

def input_student_id():

    while True:

        try:
            student_id = int(input("Enter student ID: "))

            if student_id <= 0:
                print("Student ID must be greater than 0!")
            else:
                return student_id

        except ValueError:
            print("Please enter a valid ID!")

def subjects_selection():

    subjects = st.load_subjects()

    print("Subjects:")
    print(", ".join(subjects))

    subject = ""

    while subject not in subjects:
        subject = input("Select a subject from the subjects list: ").capitalize()
        if subject not in subjects:
            print("This subject does not exist!")
        else:
            return subject

def feature_selection(excluded_feature=None):

    print("\nFeatures:")
    print("1. Average score")
    print("2. Attendance")
    print("3. Subject grade")

    feature = 0

    while feature not in [1, 2, 3] or feature == excluded_feature:

        try:
            feature = int(input("Select a feature: "))

            if feature not in [1, 2, 3]:
                print("Select 1, 2 or 3!")

            elif feature == excluded_feature:
                print("You already selected this feature!")

        except ValueError:
            print("Enter a number!")

    return feature

def operation_selection():

    operation = ""

    while operation not in [">=", "<="]:

        operation = input("Select operation (>= or <=): ")

        if operation not in [">=", "<="]:
            print("Invalid operation!")

    return operation

def input_percentile():

    while True:
        try:
            option = int(input("Select a percentile (25, 50, 75, 90): "))

            if option not in [25, 50, 75, 90]:
                print("Invalid percentile!")

            else:
                return option

        except ValueError:
            print("Please enter a valid percentile!")
