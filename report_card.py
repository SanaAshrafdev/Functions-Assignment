
SUBJECTS = ("English", "Maths", "Computer")


# Step 1: Get marks
def get_marks(subject):

    while True:
        marks = input(subject + " marks: ")

        if marks.isdigit():

            marks = int(marks)

            if 0 <= marks <= 100:
                break

        print("Invalid marks, try again")

    return marks


# Step 2: Calculate total, percentage and grade
def calculate_result(marks):

    total = sum(marks)
    percentage = round((total / 300) * 100, 2)

    if percentage >= 80:
        grade = "A"

    elif percentage >= 70:
        grade = "B"

    elif percentage >= 60:
        grade = "C"

    elif percentage >= 50:
        grade = "D"

    else:
        grade = "F"

    return (total, percentage, grade)


# Step 3: Print report card
def print_report(name, marks):

    total, percentage, grade = calculate_result(marks)

    print("\n------ Report Card ------")
    print("Name:", name)

    for subject, mark in zip(SUBJECTS, marks):
        print(subject, ":", mark)

    print("Total:", total)
    print("Percentage:", percentage, "%")
    print("Grade:", grade)

    if grade == "F":
        print("Result: Fail")
    else:
        print("Result: Pass")


# Step 4: Find class topper
def find_topper(students):

    topper_name = ""
    highest_percentage = -1

    for name, marks in students:

        total, percentage, grade = calculate_result(marks)

        if percentage > highest_percentage:
            highest_percentage = percentage
            topper_name = name

    return (topper_name, highest_percentage)


# Main Program

students = []

# Ask number of students
number_of_students = int(input("How many students? "))


# Get information of every student
for i in range(number_of_students):

    name = input("Student " + str(i + 1) + " name: ").title()

    marks = []

    for subject in SUBJECTS:

        mark = get_marks(subject)
        marks.append(mark)

    # Store student as tuple
    students.append((name, tuple(marks)))


# Print report cards
for name, marks in students:

    print_report(name, marks)


# Find class topper
topper_name, topper_percentage = find_topper(students)

print("\nTopper:", topper_name, "(", topper_percentage, "%)")


# Calculate class average
total_percentage = 0

for name, marks in students:

    total, percentage, grade = calculate_result(marks)

    total_percentage += percentage


if number_of_students > 0:

    class_average = round(total_percentage / number_of_students, 2)

    print("Class average:", class_average, "%")


# Bonus 1: Count passed and failed students

passed = 0
failed = 0

for name, marks in students:

    total, percentage, grade = calculate_result(marks)

    if grade == "F":
        failed += 1
    else:
        passed += 1

print("\nPassed Students:", passed)
print("Failed Students:", failed)


# Bonus 2: Rank students from highest to lowest

ranked_students = []

for name, marks in students:

    total, percentage, grade = calculate_result(marks)

    ranked_students.append((name, percentage))


ranked_students.sort(key=lambda x: x[1], reverse=True)

print("\n------ Student Ranking ------")

for name, percentage in ranked_students:

    print(name, "-", percentage, "%")


# Bonus 3: Highest marks in each subject

print("\n------ Highest Marks in Each Subject ------")

for i in range(len(SUBJECTS)):

    highest_marks = 0

    for name, marks in students:

        if marks[i] > highest_marks:
            highest_marks = marks[i]

    print(SUBJECTS[i], ":", highest_marks)

