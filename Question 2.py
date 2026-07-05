print("PERSONAL POCKET CGPA CALCULATOR (PPC)")
print("-------------------------------------")

num_courses = int(input("Enter number of courses: "))

total_grade_points = 0
total_units = 0

for i in range(num_courses):
    print("\nCourse", i + 1)

    score = float(input("Enter score: "))
    unit = int(input("Enter course unit: "))

    # Selection control statement
    if score >= 70:
        gp = 5
        grade = "A"
    elif score >= 60:
        gp = 4
        grade = "B"
    elif score >= 50:
        gp = 3
        grade = "C"
    elif score >= 45:
        gp = 2
        grade = "D"
    elif score >= 40:
        gp = 1
        grade = "E"
    else:
        gp = 0
        grade = "F"

    print("Grade:", grade)
    print("Grade Point:", gp)

    total_grade_points += gp * unit
    total_units += unit

cgpa = total_grade_points / total_units

print("\n----------------------")
print("TOTAL UNITS =", total_units)
print("CGPA =", round(cgpa, 2))
print("----------------------")

# CGPA Classification
if cgpa >= 4.50:
    print("Class: First Class")
elif cgpa >= 3.50:
    print("Class: Second Class Upper")
elif cgpa >= 2.40:
    print("Class: Second Class Lower")
elif cgpa >= 1.50:
    print("Class: Third Class")
else:
    print("Class: Pass")