import unittest


# Milestones 1 and 3
class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.__grades = []

    def get_grades(self):
        return self.__grades.copy()

    def add_grades(self, grade):
        if 0 <= grade <= 100:
            self.__grades.append(grade)
        else:
            print("Invalid grade:", grade, "- must be between 0 and 100")

    def calculate_average(self):
        if len(self.__grades) == 0:
            return 0
        return sum(self.__grades) / len(self.__grades)

    def calculate_grade(self):
        if len(self.__grades) == 0:
            return "N/A"
        avg = self.calculate_average()
        if avg >= 70:
            return "A"
        elif avg >= 60:
            return "B"
        elif avg >= 50:
            return "C"
        elif avg >= 40:
            return "D"
        else:
            return "F"

    def display_info(self):
        print("Name:", self.name)
        print("ID:", self.student_id)
        print("Grades:", self.get_grades())
        print("Average:", round(self.calculate_average(), 2))


# Milestone 4
class UndergraduateStudent(Student):
    def __init__(self, name, student_id, major):
        super().__init__(name, student_id)
        self.major = major

    def display_info(self):
        print("--- Undergraduate Student ---")
        super().display_info()
        print("Major:", self.major)


class GraduateStudent(Student):
    def __init__(self, name, student_id, program_title):
        super().__init__(name, student_id)
        self.program_title = program_title

    def display_info(self):
        print("--- Graduate Student ---")
        super().display_info()
        print("Program:", self.program_title)


# Milestone 6
def grades_sort(students):
    students = list(students)
    n = len(students)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if students[j].calculate_average() > students[j + 1].calculate_average():
                students[j], students[j + 1] = students[j + 1], students[j]
    return students


# Milestone 7
def save_students(students, filename):
    with open(filename, "w") as file:
        for s in students:
            if isinstance(s, GraduateStudent):
                student_type = "Graduate"
                extra = s.program_title
            else:
                student_type = "Undergraduate"
                extra = s.major
            grades_text = ";".join(str(g) for g in s.get_grades())
            line = student_type + "," + s.name + "," + str(s.student_id) + "," + extra + "," + grades_text
            file.write(line + "\n")
    print(len(students), "students saved to", filename)


def read_students(filename):
    students = []
    try:
        file = open(filename, "r")
    except FileNotFoundError:
        print("Error: the file", filename, "does not exist.")
        return students

    with file:
        for line in file:
            line = line.strip()
            if line == "":
                continue
            parts = line.split(",")
            if len(parts) != 5:
                print("Skipped a line with the wrong format:", line)
                continue
            student_type = parts[0]
            name = parts[1]
            student_id = parts[2]
            extra = parts[3]
            grades_text = parts[4]

            if student_type == "Graduate":
                s = GraduateStudent(name, student_id, extra)
            else:
                s = UndergraduateStudent(name, student_id, extra)

            if grades_text != "":
                for g in grades_text.split(";"):
                    s.add_grades(float(g))

            students.append(s)

    return students


# Milestone 8
class StudentTest(unittest.TestCase):
    def test_calculate_grades(self):
        student = Student("Ali", 23)

        student.add_grades(80)
        student.add_grades(90)
        student.add_grades(100)
        self.assertEqual(student.calculate_average(), 90)

    def test_invalid_grades(self):
        student = Student("Ali", 23)

        student.add_grades(-1)
        student.add_grades(101)
        self.assertEqual(student.get_grades(), [])

        student.add_grades(0)
        student.add_grades(100)
        self.assertEqual(student.get_grades(), [0, 100])

    def test_no_grades(self):
        student = Student("Ali", 23)
        self.assertEqual(student.get_grades(), [])
        self.assertEqual(student.calculate_average(), 0)
        self.assertEqual(student.calculate_grade(), "N/A")

    def test_no_existingfile(self):
        filename = "test_student.txt"
        student1 = UndergraduateStudent("Ali", 23, "Engineering")
        student2 = GraduateStudent("Ahmed", 24, "Masters Degree")

        student1.add_grades(80)
        student1.add_grades(90)
        student2.add_grades(70)
        student2.add_grades(100)

        save_students([student1, student2], filename)
        saved_students = read_students(filename)
        self.assertEqual(len(saved_students), 2)

        self.assertIsInstance(saved_students[0], UndergraduateStudent)
        self.assertEqual(saved_students[0].name, "Ali")
        self.assertEqual(saved_students[0].student_id, "23")
        self.assertEqual(saved_students[0].major, "Engineering")
        self.assertEqual(saved_students[0].get_grades(), [80.0, 90.0])

        self.assertIsInstance(saved_students[1], GraduateStudent)
        self.assertEqual(saved_students[1].name, "Ahmed")
        self.assertEqual(saved_students[1].student_id, "24")
        self.assertEqual(saved_students[1].program_title, "Masters Degree")
        self.assertEqual(saved_students[1].get_grades(), [70.0, 100.0])


    def test_missing_file(self):
        filename = "missing_student.txt"
        students = read_students(filename)

        self.assertEqual(students, [])


# Milestone 9
def main():
    filename = "students.txt"
    students = []
    while True:
        print("\n1. Add a student")
        print("2. Enter grades")
        print("3. Display students")
        print("4. Display students sorted by average")
        print("5. Save records")
        print("6. Retrieve records")
        print("0. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            student_type = input("Type (1 = Undergraduate, 2 = Graduate): ").strip()
            if student_type not in ("1", "2"):
                print("Invalid type.")
                continue
            name = input("Name: ").strip()
            student_id = input("ID: ").strip()
            if student_type == "1":
                extra = input("Major: ").strip()
            else:
                extra = input("Program title: ").strip()

            values = (name, student_id, extra)
            if "" in values or any("," in v or ";" in v for v in values):
                print("Fields cannot be empty or contain commas or semicolons.")
                continue

            if any(str(s.student_id) == student_id for s in students):
                print("A student with this ID already exists.")
                continue

            if student_type == "1":
                students.append(UndergraduateStudent(name, student_id, extra))
            else:
                students.append(GraduateStudent(name, student_id, extra))
            print("Student added.")

        elif choice == "2":
            student_id = input("Student ID: ").strip()
            found = None
            for s in students:
                if str(s.student_id) == student_id:
                    found = s
                    break
            if found is None:
                print("Student not found.")
                continue
            print("Enter grades between 0 and 100. Type done to finish.")
            while True:
                text = input("Grade: ").strip()
                if text.lower() == "done":
                    break
                try:
                    found.add_grades(float(text))
                except ValueError:
                    print("Please enter a number.")

        elif choice == "3":
            if not students:
                print("No students yet.")
            for s in students:
                print()
                s.display_info()

        elif choice == "4":
            if not students:
                print("No students yet.")
            for s in grades_sort(students):
                print()
                s.display_info()

        elif choice == "5":
            save_students(students, filename)

        elif choice == "6":
            loaded = read_students(filename)
            if loaded:
                students = loaded
                print(len(loaded), "students loaded.")
            else:
                print("No students were loaded.")

        elif choice == "0":
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
