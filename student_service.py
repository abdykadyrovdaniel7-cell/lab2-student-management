from student import Student


def validate_grades(grades):
    return (
        isinstance(grades, list)
        and all(
            isinstance(g, (int, float))
            and not isinstance(g, bool)
            and 0 <= g <= 100
            for g in grades
        )
    )

def add_student(students, name, grades):
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Имя не должно быть пустым")
    if not validate_grades(grades):
        raise ValueError("Некорректные оценки")
    student = Student(name.strip(), grades.copy())
    students.append(student)
    return student

def find_student(students, name):
    for student in students:
        if student.name.casefold() == name.casefold():
            return student
    return None

def remove_student(students, name):
    student = find_student(students, name)
    if student is None:
        return False
    students.remove(student)
    return True

def get_student_names(students):
    return [student.name for student in students]