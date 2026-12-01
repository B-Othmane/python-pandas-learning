from pathlib import Path

import utils as ut
import inputs as inp
import storage as st
import stats

if not Path(st.config_file).is_file():
    raise SystemExit("Run python student_analyzer/setup_demo.py to create the sample dataset first.")
if not Path(st.data_file).is_file() or Path(st.data_file).stat().st_size == 0:
    st.create_data_file()

option = -1

while option != 0:
    try:
        ut.main_menu()

        option = int(input("Select an option: "))

        if option not in [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]:
                    print("Invalid input!")
        elif option not in (0, 1, 17) and not st.load_ids():
            print("There are no students yet. Add a student from the main menu.")
        else:
            match option:
                case 1:
                    ut.add_student()

                case 2:
                    ut.view_all_students()

                case 3:

                    student_id = inp.input_student_id()

                    student_index = ut.get_student_index(student_id)

                    if student_index is None:
                        print("Student ID not found!")
                        continue

                    print("-------------------------------------")
                    ut.display_infos(student_id)
                    print("-------------------------------------")

                    search_option = -1

                    while search_option != 0:

                        try:

                            ut.search_menu()

                            search_option = int(input("Select an option: "))

                            if search_option not in [0, 1, 2]:
                                print("Invalid input!")

                            else:

                                match search_option:

                                    case 1:

                                        update_option = -1

                                        while update_option != 0:

                                            try:

                                                ut.update_menu()

                                                update_option = int(
                                                    input("Select an option: ")
                                                )

                                                if update_option not in [0, 1, 2, 3]:
                                                    print("Invalid input!")

                                                else:

                                                    match update_option:

                                                        case 1:
                                                            print("Update name")
                                                            ut.update_name(student_id)

                                                        case 2:
                                                            print("Update grades")
                                                            ut.update_grades(student_id)

                                                        case 3:
                                                            print("Update attendance")
                                                            ut.update_attendance(student_id)

                                            except ValueError:
                                                print("Invalid input! Try again")

                                    case 2:

                                        confirmation = input("Delete this student? Type yes to confirm: ")

                                        if confirmation.strip().lower() == "yes":

                                            st.delete_student(student_id)
                                            break

                                        else:
                                            print("Deletion cancelled.")

                        except ValueError:
                            print("Invalid input! Try again")

                case 4:
                    stats.dataset_overview()

                case 5:
                    stats.subject_stats()

                case 6:
                    stats.student_stats()

                case 7:
                    ranking_option = -1

                    while ranking_option != 0:
                        try:
                            ut.ranking_menu()
                            ranking_option = int(input("Select an option: "))

                            if ranking_option not in [0, 1, 2]:
                                print("Invalid option!")

                            else:
                                match ranking_option:
                                    case 1:
                                        stats.avg_score_ranking()

                                    case 2:
                                        stats.weighted_score_ranking()

                        except ValueError:
                            print("Invalid input! Try again")

                case 8:
                    stats.filter_students()

                case 9:
                    stats.get_percentiles()

                case 10:
                    try:

                        ut.outlier_menu()

                        outlier_option = int(input("Select an option: "))

                        if outlier_option not in [0, 1, 2]:
                            print("Invalid input!")

                        else:

                            match outlier_option:

                                case 1:
                                    stats.avg_scores_outlier_detection()

                                case 2:
                                    stats.attendance_outlier_detection()

                    except ValueError:
                        print("Invalid input! Try again")


                case 11:
                    stats.z_score_analysis()

                case 12:
                    stats.attendance_normalization()

                case 13:
                    try:

                        ut.correlation_menu()

                        correlation_option = int(input("Select an option: "))

                        if correlation_option not in [0, 1, 2]:
                            print("Invalid input!")

                        else:

                            match correlation_option:

                                case 1:
                                    stats.attendance_avg_grade_correlation()

                                case 2:
                                    stats.subjects_correlation()

                    except ValueError:
                        print("Invalid input! Try again")

                case 14:
                    stats.simulate_grade_changes()

                case 15:
                    stats.export_analysis_report()

                case 16:
                    try:

                        ut.missing_data_menu()

                        missing_option = int(input("Select an option: "))

                        if missing_option not in [0, 1, 2]:
                            print("Invalid input!")

                        else:

                            match missing_option:

                                case 1:
                                    stats.missing_data_report()

                                case 2:
                                    stats.create_cleaned_grades_copy()

                    except ValueError:
                        print("Invalid input! Try again")

                case 17:
                    stats.random_data_demo()


    except ValueError:
        print("Invalid input! Try again")
