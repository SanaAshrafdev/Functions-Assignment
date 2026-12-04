# Q2. Welcome Message (Default Parameter)
# Write greet_student(name, course="Python") that returns a welcome message.


def greet_student(name, course="Python"):
    return "Welcome " + name + " to the " + course + " class"


print(greet_student("Sara"))
print(greet_student("Ali", "Django"))