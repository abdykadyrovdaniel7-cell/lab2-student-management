from student import Student
from student_service import (
    add_student,
    find_student,
    get_student_names,
    remove_student,
    validate_grades,
)


def test_calculate_average():
    student = Student("Асан", [90, 80, 70])
    assert student.calculate_average() == 80

def test_empty_grades():
    student = Student("Асан", [])
    assert student.calculate_average() == 0

def test_validate_grades():
    assert validate_grades([90, 80, 70])

def test_invalid_grades():
    assert not validate_grades([110, 80])
    assert not validate_grades([-5, 90])

def test_add_student():
    students = []
    student = add_student(students, "Асан", [90, 80])
    assert len(students) == 1
    assert student.name == "Асан"

def test_add_student_invalid_name():
    students = []
    try:
        add_student(students, "", [90, 80])
    except ValueError:
        pass
    else:
        assert False, "Expected ValueError"

def test_find_student():
    students = [
        Student("Асан", [90]),
        Student("Айжан", [85]),
    ]
    assert find_student(students, "Асан") is not None

def test_find_student_case_insensitive():
    students = [Student("Асан", [90])]
    assert find_student(students, "асан") is not None

def test_remove_student():
    students = [Student("Асан", [90])]
    assert remove_student(students, "Асан")
    assert len(students) == 0

def test_remove_missing_student():
    students = [Student("Асан", [90])]
    assert not remove_student(students, "Бакыт")

def test_get_student_names():
    students = [
        Student("Асан", [90]),
        Student("Айжан", [85]),
    ]
    assert get_student_names(students) == ["Асан", "Айжан"]



def test_find_missing_student():
    students = [Student("Асан", [90])]

    assert find_student(students, "Бакыт") is None


def test_remove_student_case_insensitive():
    students = [Student("Асан", [90])]

    assert remove_student(students, "асан")
    assert len(students) == 0


def test_remove_student_keeps_other_students():
    students = [
        Student("Асан", [90]),
        Student("Айжан", [85])
    ]

    assert remove_student(students, "Асан")
    assert len(students) == 1
    assert students[0].name == "Айжан"
