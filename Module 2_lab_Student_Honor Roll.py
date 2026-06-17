# Name: Oluwakemi Osho
# File Name: Module 2_Lab_Student_Honor Roll.py
# Description: This program accepts student names and GPAs,
# then determines whether the student qualifies for the
# Dean's List or the Honor Roll.

while True:
    last_name = input("Enter student's last name: ")

    if last_name.upper() == "ZZZ":
        print("Program terminated.")
        break

    first_name = input("Enter student's first name: ")
    gpa = float(input("Enter student's GPA: "))

    if gpa >= 3.5:
        print(f"{first_name} {last_name} has made the Dean's List.")

    if gpa >= 3.25:
        print(f"{first_name} {last_name} has made the Honor Roll.")

    print()