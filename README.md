# Student Grade Management System

A terminal application for teachers to record students, enter grades, rank students by average, and keep records in a text file. Written in Python 3 using object-oriented programming.

| | |
|---|---|
| **Module** | KH4001ENG Engineering Programming and Applications |
| **Author** | Anas Ahmed |

---

## 1. Project Description

The Student Grade Management System helps a teacher manage student records. The teacher can add undergraduate and graduate students, enter their grades, see each student's average and letter grade, rank the students by average, and save the records to a text file and load them again.

The teacher works through a numbered text menu in the terminal: type a number (for example `1` to add a student or `4` to rank students), then answer the questions the program asks. Behind the menu, every student is an object, so the same code handles the grades, average and display of both student types.

## 2. Objectives

- Keep a record of each student (name, ID, type, grades).
- Accept only valid grades (0 to 100) and calculate each student's average and letter grade.
- Rank students by their average grade.
- Save the records to a text file and load them again, without crashing if the file is missing.
- Apply object-oriented programming, testing, version control, documentation and deployment.

## 3. Features

- Add undergraduate students (with a major) and graduate students (with a program title).
- Enter grades with validation: values outside 0–100 and non-numbers are refused.
- Calculate the average and the letter grade (A–F) of each student.
- Display each student's information, with a different display for each student type.
- Sort students in ascending order of average grade.
- Save records to `students.txt` and retrieve them later.
- Safe handling of a missing file, a badly formatted line in the file, invalid grades, duplicate IDs and students with no grades.
- Five automated test cases.

## 4. Requirements

- Python 3.10 or newer (developed with Python 3.14 on Windows)
- Git (to download the project)
- No external libraries: the program only uses `unittest`, which comes with Python

## 5. Installation

1. Check that Python and Git are installed:
   ```bash
   python3 --version
   git --version
   ```
2. Download the project:
   ```bash
   git clone https://github.com/anasahmed-ent/Student-grade-management-system.git
   cd Student-grade-management-system
   ```
3. Nothing else needs to be installed.

On Windows, type `python` instead of `python3` in all commands.

## 6. Usage

Start the program:
```bash
python3 main.py
```

| Option | What it does |
|---|---|
| `1` Add a student | Choose 1 = Undergraduate or 2 = Graduate, then enter name, ID, and major or program title |
| `2` Enter grades | Enter the student's ID, then grades from 0 to 100; type `done` to stop |
| `3` Display students | Shows every student in the order they were added |
| `4` Display students sorted by average | Shows students from the lowest to the highest average |
| `5` Save records | Writes all students to `students.txt` |
| `6` Retrieve records | Loads the students saved in `students.txt` |
| `0` Exit | Closes the program |

Input checks:
- A grade outside 0–100 is refused: `Invalid grade: 105.0 - must be between 0 and 100`
- A grade that is not a number is refused: `Please enter a number.`
- Empty fields, commas and semicolons are refused when adding a student, because commas and semicolons are used in the save file.
- Two students cannot have the same ID: `A student with this ID already exists.`

Example session:
```
Choose: 1
Type (1 = Undergraduate, 2 = Graduate): 1
Name: Youssef Samir
ID: 1002
Major: Mechanical Engineering
Student added.

Choose: 2
Student ID: 1002
Enter grades between 0 and 100. Type done to finish.
Grade: 55
Grade: 105
Invalid grade: 105.0 - must be between 0 and 100
Grade: 61
Grade: 48
Grade: done

Choose: 4

--- Undergraduate Student ---
Name: Youssef Samir
ID: 1002
Grades: [55.0, 61.0, 48.0]
Average: 54.67
Major: Mechanical Engineering
```

Screenshots from VS Code with three students entered in this order: Hady Aly, Sara Mahmoud, Ahmed Hassan.

**Option 3 – students in the order they were entered** (averages 74.0, 54.33, 76.0):

![Students as entered](screenshots/entered.png)

**Option 4 – the same students sorted by average, lowest to highest** (54.33, 74.0, 76.0):

![Students sorted by average](screenshots/sorted.png)

## 7. Code Breakdown

### Design

```
                 Student
     (name, student_id, __grades)
                    │
        ┌───────────┴───────────┐
UndergraduateStudent      GraduateStudent
     (+ major)            (+ program_title)
```

- `Student` holds everything both student types share. The grades list is **private** (`__grades`), so it can only be changed through `add_grades()`, which checks the value first.
- The two subclasses **inherit** from `Student`, add one attribute each, and **override** `display_info()` to print their own heading and extra detail.
- Separate functions handle sorting and the text file, and `main()` connects everything to the menu.

**How data moves:** menu input → `Student` objects → processing (average, letter grade, sorting) → `students.txt` → back into objects when the records are retrieved.

**Save file format** (one student per line):
```
Type,Name,ID,Major or Program,grade1;grade2;grade3
Undergraduate,Mona Adel,1001,Computer Science,72.0;85.0;90.0
```

### Code reference

All the code is in `main.py`, and each part is labelled in the code with its milestone.

| Milestone | Code | Purpose |
|---|---|---|
| 1, 3 | `Student(name, student_id)` | Base class with a private `__grades` list |
| 3 | `get_grades()` | Returns a copy of the grades list, so the private list cannot be changed from outside |
| 3 | `add_grades(grade)` | Adds the grade only if 0 ≤ grade ≤ 100, otherwise prints an error |
| 3 | `calculate_average()` | Average of the grades; returns 0 when there are no grades |
| 3 | `calculate_grade()` | Letter grade from the average; returns `"N/A"` when there are no grades |
| 3 | `display_info()` | Prints name, ID, grades and average (rounded to 2 decimals) |
| 4 | `UndergraduateStudent` | Adds `major`; overrides `display_info()` |
| 4 | `GraduateStudent` | Adds `program_title`; overrides `display_info()` |
| 6 | `grades_sort(students)` | Returns a sorted copy of the list (the original order is kept for option 3). Bubble sort by average, ascending. Each pass swaps neighbours that are out of order, so it takes O(n²) comparisons, which is fine for a class list |
| 7 | `save_students(students, filename)` | Writes one line per student; uses `with open(...)` so the file is always closed |
| 7 | `read_students(filename)` | Rebuilds the objects from the file; catches `FileNotFoundError`, prints a message and returns an empty list; skips any line with the wrong format instead of crashing |
| 8 | `StudentTest` | Five `unittest` test cases |
| 9 | `main()` | The teacher's menu; also refuses a duplicate student ID |

**Letter grades** used by `calculate_grade()`:

| A | B | C | D | F |
|---|---|---|---|---|
| 70+ | 60–69 | 50–59 | 40–49 | below 40 |

## 8. Testing

Run the tests:
```bash
python3 -m unittest main -v
```
**Result: all 5 tests pass.**

| Test method | Situation checked | Input | Expected outcome |
|---|---|---|---|
| `test_calculate_grades` | Valid grades | 80, 90, 100 | Average = 90 |
| `test_invalid_grades` | Grades out of range | -1, 101, then 0, 100 | -1 and 101 refused; 0 and 100 kept |
| `test_no_grades` | Student without grades | – | Average 0, grade "N/A", no crash |
| `test_no_existingfile` | Reading a saved file | Two saved students | Type, name, ID, major/program and grades read back correctly |
| `test_missing_file` | File does not exist | `missing_student.txt` | Message shown, empty list returned, no crash |

![Test results](screenshots/tests.png)

## 9. Deployment on the Target Device

The application was deployed and tested on the target device through the **LabEx online simulator**. The program only needs Python 3 and a terminal, so the same steps work on any target device that runs Python.

1. Open the LabEx simulator in a web browser and start the target device.
2. Open a terminal and check that Python is available:
   ```bash
   python3 --version
   ```
3. Get the code onto the device, either by cloning the repository:
   ```bash
   git clone https://github.com/anasahmed-ent/Student-grade-management-system.git
   cd Student-grade-management-system
   ```
   or by creating a file called `main.py` and pasting in the code from this repository.
4. Run the application:
   ```bash
   python3 main.py
   ```
5. Check that it works on the device:
   - Add a student
   - Enter grades (try `105` to see it refused)
   - Save records (option 5)
   - Exit, run the program again, and retrieve the records (option 6)
6. Run the tests on the device:
   ```bash
   python3 -m unittest main -v
   ```
   All 5 tests should pass.

## 10. Repository Structure

| File | Description |
|---|---|
| `main.py` | All the code: classes, sorting, file handling, tests and the menu |
| `students.txt` | Example records saved by the program (used with option 6) |
| `screenshots/` | Screenshots of the program and the test results |
| `.gitignore` | Keeps `__pycache__` and temporary test files out of the repository |
| `README.md` | This documentation |

## 11. Declaration of AI Use

> I declare that Generative AI was used to support document structure, documentation writing, and project organisation. The use of AI-generated content did not exceed 40% of the submitted work. I have independently reviewed and verified all technical content, sources, references, calculations, engineering decisions, and submitted work.

How I used AI (Claude), with examples:

- **Documentation.** I gave the AI my finished `main.py`, and it drafted this README from my code. For example, it turned the if/elif conditions in my `calculate_grade()` method into the letter-grade table, and it explained that my `grades_sort()` is a bubble sort. I checked every method name, number and grade boundary against my code.
- **Test table.** The AI matched each of my five `unittest` methods to the test cases required in the brief, wrote down their inputs and expected outcomes, and ran them to confirm they all pass.
