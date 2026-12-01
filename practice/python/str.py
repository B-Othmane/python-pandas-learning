username = input("Enter username: ")

if len(username) > 12 or username.count(" ") != 0 or username.isdigit == True:
    print(f"{username} is not valid")
else:
    print(f"{username} is valid!")
