
# Kyle Nguyen
# Name of file is Module2Lab.py
# This application will ask for a last name, first name, and a GPA. It will use that information to determine if the student
# has achieved the Dean's List by having a 3.5 GPA or higher, or the Honor roll if between 3.25 and 3.5
# Repo URL: https://github.com/eryial-a/Module-2-Lab 

lastName = input("Enter your last name (or enter 'ZZZ' to quit):")
if lastName == "ZZZ":
    print("Application quitting.")
else:
    firstName = input("Enter your first name:")
    gradePointAverage = float(input("Enter your GPA:"))
    if gradePointAverage >= 3.25:
        if gradePointAverage >= 3.5:
            print(f"Congratulations {firstName} {lastName}! You made the Dean's List!")
        else:
            print(f"Congratulations {firstName} {lastName}! You made the Honor Roll!")
    else:
        print(f"Unfortunately, {firstName} {lastName}, you did not make the Honor Roll.")
