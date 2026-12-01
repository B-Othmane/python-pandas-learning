import utils

option = -1
while option != 0:
    try:
        utils.main_menu()

        option = int(input("Select an option:"))
        if option not in [0, 1, 2, 3, 4, 5, 6, 7]:
            print("Invalid input!")
        else:
            match option:
                case 1:
                    utils.overview()

                case 2:
                    stats_option = -1
                    while stats_option != 0:
                        try:
                            utils.stats_menu()

                            stats_option = int(input("Select an option:"))
                            if stats_option not in [0, 1, 2, 3]:
                                print("Invalid input!")
                            else:
                                match stats_option:
                                    case 1:
                                        utils.num_stats()

                                    case 2:
                                        utils.athletes_stats()

                                    case 3:
                                        percentile_option = -1
                                        while percentile_option != 0:
                                            try:
                                                utils.percentiles_menu()

                                                percentile_option = int(input("Select an option:"))
                                                if percentile_option not in [0, 1, 2, 3, 4]:
                                                    print("Invalid input!")
                                                elif percentile_option != 0:
                                                    utils.percentiles(option=percentile_option)

                                            except ValueError:
                                                print("Invalid input! Try again")
                        except ValueError:
                            print("Invalid input! Try again")


                case 3:
                    while True:
                        print("\nChoose first feature (minimum condition):")

                        utils.filter_menu()

                        print("0. Quit")

                        try:
                            option1 = int(input("Feature: "))

                            if option1 == 0:
                                break

                            if option1 < 1 or option1 > 4:
                                print("Invalid option.")
                                continue

                            v1 = float(input("Minimum value: "))

                            print("\nChoose second feature (maximum condition):")

                            utils.filter_menu()

                            option2 = int(input("Feature: "))

                            if option2 < 1 or option2 > 4:
                                print("Invalid option.")
                                continue

                            v2 = float(input("Maximum value: "))

                            utils.filter(option1, v1, option2, v2)

                        except ValueError:
                            print("Invalid input. Enter numbers only.")

                case 4:
                    pass

                case 5:
                    pass

                case 6:
                    pass

                case 7:
                    utils.display_data()
    except ValueError:
        print("Invalid input! Try again")
