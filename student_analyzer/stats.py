import storage as st
import numpy as np
import utils as ut
import inputs as inp
import csv

def load_student_z_scores():

    grades = st.load_grades()

    student_averages = np.nanmean(grades, axis=1)

    class_average = np.nanmean(student_averages)
    class_std = np.nanstd(student_averages)

    if np.isclose(class_std, 0):
        return np.zeros_like(student_averages)

    z_scores = (student_averages - class_average) / class_std

    return z_scores

def load_weighted_averages():

    grades = st.load_grades()
    if grades.size == 0:
        return np.empty(0, dtype=float)

    weights = st.load_weights()

    if grades.shape[1] != len(weights):
        raise ValueError("Number of weights doesn't match number of subjects!")

    if not np.isclose(np.sum(weights), 1.0):
        raise ValueError("Subject weights must add up to 1!")

    student_means = np.nanmean(grades, axis=1)

    student_means = student_means[:, np.newaxis]

    cleaned_grades = np.where(
        np.isnan(grades),
        student_means,
        grades
    )

    weighted_averages = cleaned_grades @ weights

    return weighted_averages

def dataset_overview():

    grades = st.load_grades()

    students = st.load_names()

    subjects = st.load_subjects()

    attendances = st.load_attendances()

    print("\n" + "=" * 60)
    print("                    DATASET OVERVIEW")
    print("=" * 60)

    print(f"\nNumber of students:          {len(students)}")
    print(f"Number of subjects:          {len(subjects)}")
    print(f"Grades array shape:          {grades.shape}")
    print(f"Grades array dimensions:     {grades.ndim}")
    print(f"Grades array size:           {grades.size}")
    print(f"Grades array data type:      {grades.dtype}")

    print("\n" + "-" * 60)

    print(f"Total missing grade count:   {np.isnan(grades).sum()}")
    print(f"Class average:               {np.nanmean(grades):.2f}")
    print(f"Overall attendance average:  {np.nanmean(attendances):.2f}%")

    print("=" * 60 + "\n")

def subject_stats():

    subjects = st.load_subjects()
    grades = st.load_grades()

    print(
        f"{'Subject':<10} | "
        f"{'Mean':>5} | "
        f"{'Med':>5} | "
        f"{'Min':>5} | "
        f"{'Max':>5} | "
        f"{'Var':>6} | "
        f"{'STD':>5} | "
        f"{'Q1':>5} | "
        f"{'Q2':>5} | "
        f"{'Q3':>5} | "
        f"{'IQR':>5}"
    )

    print("-" * 86)

    for subject in range(len(subjects)):

        data = grades[:, subject]

        print(
            f"{subjects[subject]:<10} | "
            f"{np.nanmean(data):>5.2f} | "
            f"{np.nanmedian(data):>5.2f} | "
            f"{np.nanmin(data):>5.2f} | "
            f"{np.nanmax(data):>5.2f} | "
            f"{np.nanvar(data):>6.2f} | "
            f"{np.nanstd(data):>5.2f} | "
            f"{np.nanpercentile(data, 25):>5.2f} | "
            f"{np.nanpercentile(data, 50):>5.2f} | "
            f"{np.nanpercentile(data, 75):>5.2f} | "
            f"{np.nanpercentile(data, 75) - np.nanpercentile(data, 25):>5.2f}"
        )

def student_stats():

    grades = st.load_grades()
    names = st.load_names()

    weighted_averages = load_weighted_averages()
    z_scores = load_student_z_scores()

    print(
        f"{'Student':<15} | "
        f"{'Average grade':>13} | "
        f"{'Highest grade':>13} | "
        f"{'Lowest grade':>12} | "
        f"{'Final grade':>11} | "
        f"{'z-score':>9}"
    )

    print("-" * 95)

    for student in range(len(names)):

        data = grades[student]

        print(
            f"{names[student]:<15} | "
            f"{np.nanmean(data):>13.2f} | "
            f"{np.nanmax(data):>13.2f} | "
            f"{np.nanmin(data):>12.2f} | "
            f"{weighted_averages[student]:>11.2f} | "
            f"{z_scores[student]:>9.2f}"
        )

def avg_score_ranking():

    names = st.load_names()

    student_id = st.load_ids()

    avg_scores = np.nanmean(st.load_grades(), axis=1)

    sorted_avg_scores_indexes = np.argsort(avg_scores)[:: -1]

    print("\n" + "=" * 60)
    print("                    AVERAGE SCORE RANKING")
    print("=" * 60)

    print(f"\n{'Rank':<8}{'ID':<8}{'Student':<25}{'Average':>10}")
    print("-" * 60)

    rank = 1

    for row in sorted_avg_scores_indexes:
        print(
            f"#{rank:<7}"
            f"{student_id[row]:<8}"
            f"{names[row]:<25}"
            f"{avg_scores[row]:>10.2f}"
        )

        rank += 1

    print("=" * 60 + "\n")

def weighted_score_ranking():

    names = st.load_names()

    student_id = st.load_ids()

    weighted_avg = load_weighted_averages()

    weighted_avg_indexes = np.argsort(weighted_avg)[:: -1]

    print("\n" + "=" * 60)
    print("                   WEIGHTED SCORE RANKING")
    print("=" * 60)

    print(f"\n{'Rank':<8}{'ID':<8}{'Student':<25}{'Weighted':>10}")
    print("-" * 60)

    rank = 1

    for row in weighted_avg_indexes:
        print(
            f"#{rank:<7}"
            f"{student_id[row]:<8}"
            f"{names[row]:<25}"
            f"{weighted_avg[row]:>10.2f}"
        )

        rank += 1

    print("=" * 60 + "\n")

def filter_students():

    print("First filter")

    ut.filter_menu()

    feature_1 = inp.feature_selection()

    data_1 = ut.get_feature_data(feature_1)

    operation_1 = inp.operation_selection()

    value_1 = float(input("Enter value: "))


    print("Second filter")

    ut.filter_menu()

    feature_2 = inp.feature_selection(feature_1)

    data_2 = ut.get_feature_data(feature_2)

    operation_2 = inp.operation_selection()

    value_2 = float(input("Enter value: "))


    filter_1 = ut.apply_filter(
        data_1,
        operation_1,
        value_1
    )

    filter_2 = ut.apply_filter(
        data_2,
        operation_2,
        value_2
    )


    final_filter = filter_1 & filter_2

    names = st.load_names()

    filtered_names = []

    for i in range(len(names)):
        if final_filter[i]:
            filtered_names.append(names[i])

    print("\nStudents matching the filters:")
    print(", ".join(filtered_names))

def get_percentiles():

    percentile_selection = inp.input_percentile()

    subject_selection = inp.subjects_selection()

    subjects = st.load_subjects()

    grades = st.load_grades()

    students = st.load_names()

    percentiles_25 = np.nanpercentile(grades, 25, axis=0)

    percentiles_50 = np.nanpercentile(grades, 50, axis=0)

    percentiles_75 = np.nanpercentile(grades, 75, axis=0)

    percentiles_90 = np.nanpercentile(grades, 90, axis=0)

    students_index = []

    match percentile_selection:

        case 25:

            for student_index in range(len(students)):
                if grades[student_index, subjects.index(subject_selection)] >= percentiles_25[subjects.index(subject_selection)]:
                    students_index.append(student_index)

            print("\n" + "=" * 60)
            print(f"              {subject_selection.upper()} - 25TH PERCENTILE")
            print("=" * 60)

            print(
                f"\n25th percentile value: "
                f"{percentiles_25[subjects.index(subject_selection)]:.2f}"
            )

            print("\nStudents at or above the 25th percentile:")
            print("-" * 60)

            print(", ".join([students[i] for i in students_index]))

            print("=" * 60 + "\n")


        case 50:

            for student_index in range(len(students)):
                if grades[student_index, subjects.index(subject_selection)] >= percentiles_50[subjects.index(subject_selection)]:
                    students_index.append(student_index)

            print("\n" + "=" * 60)
            print(f"              {subject_selection.upper()} - 50TH PERCENTILE")
            print("=" * 60)

            print(
                f"\n50th percentile value: "
                f"{percentiles_50[subjects.index(subject_selection)]:.2f}"
            )

            print("\nStudents at or above the 50th percentile:")
            print("-" * 60)

            print(", ".join([students[i] for i in students_index]))

            print("=" * 60 + "\n")


        case 75:

            for student_index in range(len(students)):
                if grades[student_index, subjects.index(subject_selection)] >= percentiles_75[subjects.index(subject_selection)]:
                    students_index.append(student_index)

            print("\n" + "=" * 60)
            print(f"              {subject_selection.upper()} - 75TH PERCENTILE")
            print("=" * 60)

            print(
                f"\n75th percentile value: "
                f"{percentiles_75[subjects.index(subject_selection)]:.2f}"
            )

            print("\nStudents at or above the 75th percentile:")
            print("-" * 60)

            print(", ".join([students[i] for i in students_index]))

            print("=" * 60 + "\n")


        case 90:

            for student_index in range(len(students)):
                if grades[student_index, subjects.index(subject_selection)] >= percentiles_90[subjects.index(subject_selection)]:
                    students_index.append(student_index)

            print("\n" + "=" * 60)
            print(f"              {subject_selection.upper()} - 90TH PERCENTILE")
            print("=" * 60)

            print(
                f"\n90th percentile value: "
                f"{percentiles_90[subjects.index(subject_selection)]:.2f}"
            )

            print("\nStudents at or above the 90th percentile:")
            print("-" * 60)

            print(", ".join([students[i] for i in students_index]))

            print("=" * 60 + "\n")

def avg_scores_outlier_detection():

    avg_scores = load_weighted_averages()

    students = st.load_names()

    q1 = np.nanpercentile(avg_scores, 25)

    q3 = np.nanpercentile(avg_scores, 75)

    iqr = q3 - q1

    lower = q1 - 1.5 * iqr

    higher = q3 + 1.5 * iqr

    valid_students = []

    for student in range(len(students)):
        if avg_scores[student] < lower or avg_scores[student] > higher:
            valid_students.append(students[student])

    print("\n" + "=" * 60)
    print("              AVERAGE SCORE OUTLIERS")
    print("=" * 60)

    print(f"\nQ1: {q1:.2f}")
    print(f"Q3: {q3:.2f}")
    print(f"IQR: {iqr:.2f}")

    print(f"\nLower bound: {lower:.2f}")
    print(f"Upper bound: {higher:.2f}")

    print("\nStudents outside the bounds:")
    print("-" * 60)

    if len(valid_students) == 0:
        print("No outliers detected.")
    else:
        print(", ".join(valid_students))

    print("=" * 60 + "\n")

def attendance_outlier_detection():

    attendances = st.load_attendances()

    students = st.load_names()

    q1 = np.nanpercentile(attendances, 25)

    q3 = np.nanpercentile(attendances, 75)

    iqr = q3 - q1

    lower = q1 - 1.5 * iqr

    higher = q3 + 1.5 * iqr

    valid_students = []

    for student in range(len(students)):
        if attendances[student] < lower or attendances[student] > higher:
            valid_students.append(students[student])

    print("\n" + "=" * 60)
    print("                 ATTENDANCE OUTLIERS")
    print("=" * 60)

    print(f"\nQ1: {q1:.2f}")
    print(f"Q3: {q3:.2f}")
    print(f"IQR: {iqr:.2f}")

    print(f"\nLower bound: {lower:.2f}")
    print(f"Upper bound: {higher:.2f}")

    print("\nStudents outside the bounds:")
    print("-" * 60)

    if len(valid_students) == 0:
        print("No outliers detected.")
    else:
        print(", ".join(valid_students))

    print("=" * 60 + "\n")

def z_score_analysis():

    students = st.load_names()

    z_scores = load_student_z_scores()

    grades = st.load_grades()

    student_averages = np.nanmean(grades, axis=1)

    class_std = np.nanstd(student_averages)

    print("\n" + "=" * 60)
    print("                     Z-SCORE ANALYSIS")
    print("=" * 60)

    if np.isclose(class_std, 0):
        print("\nZ-scores cannot be meaningfully calculated.")
        print("All students have the same average score.")
        print("\n" + "=" * 60)
        return

    print("\nStudent                     Average       Z-Score")
    print("-" * 60)

    for student_index in range(len(students)):
        print(
            f"{students[student_index]:<27}"
            f"{student_averages[student_index]:>8.2f}"
            f"{z_scores[student_index]:>14.2f}"
        )

    highest_index = np.nanargmax(z_scores)

    lowest_index = np.nanargmin(z_scores)

    print("\n" + "-" * 60)

    print(
        f"Highest Z-Score: {students[highest_index]} "
        f"({z_scores[highest_index]:.2f})"
    )

    print(
        f"Lowest Z-Score:  {students[lowest_index]} "
        f"({z_scores[lowest_index]:.2f})"
    )

    print("=" * 60 + "\n")

def attendance_normalization():

    attendances = st.load_attendances()

    students = st.load_names()

    minimum = np.nanmin(attendances)

    maximum = np.nanmax(attendances)

    if np.isclose(maximum, minimum):
        print("\n" + "=" * 60)
        print("                ATTENDANCE NORMALIZATION")
        print("=" * 60)

        print("\nNormalization cannot be calculated.")
        print("All students have the same attendance value.")

        print("=" * 60 + "\n")

        return

    normalized_attendances = (
        (attendances - minimum) /
        (maximum - minimum)
    )

    print("\n" + "=" * 60)
    print("                ATTENDANCE NORMALIZATION")
    print("=" * 60)

    print("\nStudent                  Attendance     Normalized")
    print("-" * 60)

    for student_index in range(len(students)):
        print(
            f"{students[student_index]:<25}"
            f"{attendances[student_index]:>8.2f}"
            f"{normalized_attendances[student_index]:>15.2f}"
        )

    print("\n" + "-" * 60)

    print(f"Original minimum attendance:   {minimum:.2f}")
    print(f"Original maximum attendance:   {maximum:.2f}")

    print(
        f"\nNormalized minimum value:      "
        f"{np.nanmin(normalized_attendances):.2f}"
    )

    print(
        f"Normalized maximum value:      "
        f"{np.nanmax(normalized_attendances):.2f}"
    )

    print("=" * 60 + "\n")

def attendance_avg_grade_correlation():

    attendances = st.load_attendances()

    grades = st.load_grades()

    student_averages = np.nanmean(grades, axis=1)

    valid_data = (
        ~np.isnan(attendances)
        & ~np.isnan(student_averages)
    )

    valid_attendances = attendances[valid_data]
    valid_averages = student_averages[valid_data]

    if len(valid_attendances) < 2:
        print("Not enough valid data to calculate correlation.")
        return

    if (
        np.isclose(np.std(valid_attendances), 0)
        or np.isclose(np.std(valid_averages), 0)
    ):
        print("Correlation cannot be calculated because one variable has no variation.")
        return

    correlation = np.corrcoef(
        valid_attendances,
        valid_averages
    )

    correlation_value = correlation[0, 1]

    print("\n" + "=" * 65)
    print("           ATTENDANCE & AVERAGE GRADE CORRELATION")
    print("=" * 65)

    print(f"\nCorrelation coefficient: {correlation_value:.2f}")

    print("\nInterpretation:")
    print("-" * 65)

    if correlation_value >= 0.5:
        print(
            "Strong positive correlation: higher attendance is associated "
            "with higher average grades."
        )

    elif correlation_value > 0:
        print(
            "Weak positive correlation: higher attendance is slightly "
            "associated with higher average grades."
        )

    elif correlation_value <= -0.5:
        print(
            "Strong negative correlation: higher attendance is associated "
            "with lower average grades."
        )

    elif correlation_value < 0:
        print(
            "Weak negative correlation: higher attendance is slightly "
            "associated with lower average grades."
        )

    else:
        print(
            "No linear correlation between attendance and average grades."
        )

    print("=" * 65 + "\n")

def subjects_correlation():

    grades = st.load_grades()

    subjects = st.load_subjects()

    number_of_subjects = len(subjects)

    correlation_matrix = np.full(
        (number_of_subjects, number_of_subjects),
        np.nan
    )

    strongest_positive = None
    strongest_positive_pair = None

    weakest_relationship = None
    weakest_pair = None


    for subject_index in range(number_of_subjects):

        correlation_matrix[subject_index, subject_index] = 1


    for first_subject in range(number_of_subjects):

        for second_subject in range(first_subject + 1, number_of_subjects):

            subject_1_grades = grades[:, first_subject]

            subject_2_grades = grades[:, second_subject]


            valid_grades = (
                ~np.isnan(subject_1_grades)
                & ~np.isnan(subject_2_grades)
            )


            valid_subject_1 = subject_1_grades[valid_grades]

            valid_subject_2 = subject_2_grades[valid_grades]


            if len(valid_subject_1) < 2:
                continue


            if (
                np.isclose(np.std(valid_subject_1), 0)
                or np.isclose(np.std(valid_subject_2), 0)
            ):
                continue


            correlation = np.corrcoef(
                valid_subject_1,
                valid_subject_2
            )[0, 1]


            correlation_matrix[
                first_subject,
                second_subject
            ] = correlation

            correlation_matrix[
                second_subject,
                first_subject
            ] = correlation


            if correlation > 0:

                if (
                    strongest_positive is None
                    or correlation > strongest_positive
                ):
                    strongest_positive = correlation

                    strongest_positive_pair = (
                        subjects[first_subject],
                        subjects[second_subject]
                    )


            if (
                weakest_relationship is None
                or abs(correlation) < abs(weakest_relationship)
            ):
                weakest_relationship = correlation

                weakest_pair = (
                    subjects[first_subject],
                    subjects[second_subject]
                )


    print("\n" + "=" * 70)
    print("                 SUBJECT CORRELATION MATRIX")
    print("=" * 70)


    print(f"\n{'Subject':<15}", end="")

    for subject in subjects:
        print(f"{subject:<12}", end="")

    print()


    print("-" * 70)


    for row in range(number_of_subjects):

        print(f"{subjects[row]:<15}", end="")

        for column in range(number_of_subjects):

            if np.isnan(correlation_matrix[row, column]):
                print(f"{'N/A':<12}", end="")

            else:
                print(
                    f"{correlation_matrix[row, column]:<12.2f}",
                    end=""
                )

        print()


    print("\n" + "-" * 70)


    if strongest_positive_pair is not None:

        print(
            f"\nStrongest positive relationship:"
        )

        print(
            f"{strongest_positive_pair[0]} and "
            f"{strongest_positive_pair[1]}"
        )

        print(
            f"Correlation: {strongest_positive:.2f}"
        )

    else:
        print("\nNo positive subject correlation was found.")


    if weakest_pair is not None:

        print(
            f"\nWeakest subject relationship:"
        )

        print(
            f"{weakest_pair[0]} and "
            f"{weakest_pair[1]}"
        )

        print(
            f"Correlation: {weakest_relationship:.2f}"
        )


    print("=" * 70 + "\n")

def missing_data_report():

    grades = st.load_grades()

    students = st.load_names()

    subjects = st.load_subjects()

    missing_count = np.isnan(grades).sum()

    print("\n" + "=" * 65)
    print("                    MISSING DATA REPORT")
    print("=" * 65)

    print(f"\nTotal missing grades: {missing_count}")

    print("\nMissing values:")
    print("-" * 65)

    if missing_count == 0:
        print("No missing grades were found.")

    else:
        print(f"{'Student':<25}{'Subject':<25}")
        print("-" * 65)

        for student_index in range(len(students)):

            for subject_index in range(len(subjects)):

                if np.isnan(grades[student_index, subject_index]):
                    print(
                        f"{students[student_index]:<25}"
                        f"{subjects[subject_index]:<25}"
                    )

    print("=" * 65 + "\n")

def create_cleaned_grades_copy():

    grades = st.load_grades()

    students = st.load_names()

    subjects = st.load_subjects()

    cleaned_grades = grades.copy()

    subject_means = np.nanmean(grades, axis=0)

    replacements = 0

    print("\n" + "=" * 70)
    print("                 CLEANED GRADES COPY")
    print("=" * 70)

    print("\nReplacement strategy: missing grade -> subject mean")
    print("\nReplaced values:")
    print("-" * 70)
    print(f"{'Student':<22}{'Subject':<22}{'Replacement':>15}")
    print("-" * 70)

    for student_index in range(len(students)):

        for subject_index in range(len(subjects)):

            if np.isnan(cleaned_grades[student_index, subject_index]):

                if np.isnan(subject_means[subject_index]):
                    continue

                cleaned_grades[student_index, subject_index] = subject_means[subject_index]

                replacements += 1

                print(
                    f"{students[student_index]:<22}"
                    f"{subjects[subject_index]:<22}"
                    f"{subject_means[subject_index]:>15.2f}"
                )

    if replacements == 0:
        print("No missing grades needed replacement.")

    print("\n" + "-" * 70)
    print(f"Missing values in original matrix: {np.isnan(grades).sum()}")
    print(f"Missing values in cleaned copy:    {np.isnan(cleaned_grades).sum()}")
    print("Original score matrix modified:    No")
    print("=" * 70 + "\n")

    return cleaned_grades

def simulate_grade_changes():

    grades = st.load_grades()

    students = st.load_names()

    subjects = st.load_subjects()

    subject_selection = inp.subjects_selection()

    subject_index = subjects.index(subject_selection)

    simulated_grades = grades.copy()

    original_subject_grades = grades[:, subject_index].copy()

    simulated_grades[:, subject_index] = (
        simulated_grades[:, subject_index] + 2
    )

    above_20 = simulated_grades[:, subject_index] > 20

    simulated_grades[above_20, subject_index] = 20

    simulated_subject_grades = simulated_grades[:, subject_index]

    differences = simulated_subject_grades - original_subject_grades

    print("\n" + "=" * 72)
    print(f"          SIMULATION: +2 POINTS TO {subject_selection.upper()}")
    print("=" * 72)

    print(
        f"\n{'Student':<25}"
        f"{'Original':>12}"
        f"{'Simulated':>15}"
        f"{'Difference':>15}"
    )

    print("-" * 72)

    for student_index in range(len(students)):

        if np.isnan(original_subject_grades[student_index]):
            print(
                f"{students[student_index]:<25}"
                f"{'N/A':>12}"
                f"{'N/A':>15}"
                f"{'N/A':>15}"
            )

        else:
            print(
                f"{students[student_index]:<25}"
                f"{original_subject_grades[student_index]:>12.2f}"
                f"{simulated_subject_grades[student_index]:>15.2f}"
                f"{differences[student_index]:>+15.2f}"
            )

    original_after_simulation = st.load_grades()

    original_unchanged = np.array_equal(
        grades,
        original_after_simulation,
        equal_nan=True
    )

    print("\n" + "-" * 72)
    print("Simulation was created using a copy of the grades matrix.")
    print(f"Original score matrix unchanged: {original_unchanged}")
    print("Simulation was not saved to the CSV file.")
    print("=" * 72 + "\n")

def random_data_demo():

    subjects = st.load_subjects()

    number_of_students = 20

    number_of_subjects = len(subjects)

    np.random.seed(42)

    random_scores = np.random.randint(
        0,
        21,
        size=number_of_students * number_of_subjects
    )

    score_matrix = random_scores.reshape(
        number_of_students,
        number_of_subjects
    )

    transposed_scores = score_matrix.T

    random_attendance = np.random.randint(
        0,
        101,
        size=(number_of_students, 1)
    )

    combined_demo_data = np.hstack(
        (score_matrix, random_attendance)
    )

    print("\n" + "=" * 70)
    print("              RANDOM DATA / RESHAPE / TRANSPOSE DEMO")
    print("=" * 70)

    print("\nRandom seed: 42")

    print(f"\nOriginal random score array shape: {random_scores.shape}")
    print(f"Reshaped score matrix shape:       {score_matrix.shape}")
    print(f"Transposed matrix shape:           {transposed_scores.shape}")
    print(f"Scores + attendance shape:         {combined_demo_data.shape}")

    print("\nOriginal 1D random scores:")
    print("-" * 70)
    print(random_scores)

    print("\nReshaped as students x subjects:")
    print("-" * 70)
    print(score_matrix)

    print("\nTransposed as subjects x students:")
    print("-" * 70)
    print(transposed_scores)

    print("\nThe demo data is temporary and was not saved.")
    print("=" * 70 + "\n")

def export_analysis_report():

    grades = st.load_grades()

    students = st.load_names()

    student_ids = st.load_ids()

    subjects = st.load_subjects()

    attendances = st.load_attendances()

    student_averages = np.nanmean(grades, axis=1)

    weighted_averages = load_weighted_averages()

    z_scores = load_student_z_scores()


    with open(
        st.analysis_report_export_file,
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)


        writer.writerow([
            "STUDENT PERFORMANCE ANALYSIS REPORT"
        ])

        writer.writerow([])


        # Dataset overview

        writer.writerow([
            "DATASET OVERVIEW"
        ])

        writer.writerow([
            "Number of students",
            len(students)
        ])

        writer.writerow([
            "Number of subjects",
            len(subjects)
        ])

        writer.writerow([
            "Total missing grades",
            np.isnan(grades).sum()
        ])

        writer.writerow([
            "Class average",
            f"{np.nanmean(grades):.2f}"
        ])

        writer.writerow([
            "Average attendance",
            f"{np.nanmean(attendances):.2f}"
        ])


        writer.writerow([])
        writer.writerow([])


        # Subject statistics

        writer.writerow([
            "SUBJECT STATISTICS"
        ])

        writer.writerow([
            "Subject",
            "Mean",
            "Median",
            "Standard Deviation",
            "Minimum",
            "Maximum",
            "Missing Grades"
        ])


        for subject_index in range(len(subjects)):

            subject_grades = grades[:, subject_index]

            writer.writerow([
                subjects[subject_index],
                f"{np.nanmean(subject_grades):.2f}",
                f"{np.nanmedian(subject_grades):.2f}",
                f"{np.nanstd(subject_grades):.2f}",
                f"{np.nanmin(subject_grades):.2f}",
                f"{np.nanmax(subject_grades):.2f}",
                np.isnan(subject_grades).sum()
            ])


        writer.writerow([])
        writer.writerow([])


        # Student statistics

        writer.writerow([
            "STUDENT STATISTICS"
        ])

        writer.writerow([
            "ID",
            "Name",
            "Average Grade",
            "Weighted Average",
            "Attendance",
            "Z-Score"
        ])


        for student_index in range(len(students)):

            if np.isnan(attendances[student_index]):
                attendance_value = "N/A"

            else:
                attendance_value = (
                    f"{attendances[student_index]:.2f}"
                )


            writer.writerow([
                student_ids[student_index],
                students[student_index],
                f"{student_averages[student_index]:.2f}",
                f"{weighted_averages[student_index]:.2f}",
                attendance_value,
                f"{z_scores[student_index]:.2f}"
            ])


    print("\n" + "=" * 60)
    print("                 ANALYSIS REPORT EXPORTED")
    print("=" * 60)

    print("\nReport successfully created:")
    print(st.analysis_report_export_file)

    print("\nThe original student data was not modified.")

    print("=" * 60 + "\n")
