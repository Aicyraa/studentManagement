students = []


class Student:
    def __init__(self, name, course, grades):
        self.studentName = name
        self.course = course
        self.grades = grades
        self.average = round(sum(grades) / len(grades), 2)
        self.status = "Passed" if self.average >= 75 else "Failed"

    def show_info(self):
        print(f'''
        Student: {self.studentName}, {self.course}
        Grades: {self.grades}
        Average: {self.average}
        Status: {self.status}
        ''')


print('"exit" to quit\n')

while True:
    name = input('Student name: ')
    if name.lower() == 'exit':
        print('Exited')
        break

    course = input('Course: ')

    try:
        num_subjects = int(input('Number of subjects: '))
    except ValueError:
        print("Invalid input! Try again.")
        continue

    grades = []
    for i in range(1, num_subjects + 1):
        while True:
            try:
                grade = float(input(f"Subject {i}: "))
                grades.append(grade)
                break
            except ValueError:
                print("Please enter a valid number!")

    students.append(Student(name, course, grades))
    print('-' * 30)

print("\n--- Student Records ---")
for student in students:
    student.show_info()
