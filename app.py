from student_service import add_student, find_student, remove_student


def main():
    students = []
    while True:
        print("\nСистема управления студентами")
        print("1. Добавить студента")
        print("2. Показать список")
        print("3. Найти студента")
        print("4. Удалить студента")
        print("5. Выход")
        choice = input("Выберите действие: ")
        if choice == "1":
            name = input("Имя студента: ")
            try:
                grades = [
                    float(x)
                    for x in input("Оценки через пробел: ").split()
                ]
                add_student(students, name, grades)
                print("Студент добавлен.")
            except ValueError as error:
                print("Ошибка:", error)
        elif choice == "2":
            if not students:
                print("Список пуст.")
            else:
                for student in students:
                    print(
                        student.name,
                        student.grades,
                        student.calculate_average(),
                    )
        elif choice == "3":
            name = input("Введите имя: ")
            student = find_student(students, name)
            if student:
                print(
                    student.name,
                    student.grades,
                    student.calculate_average(),
                )
            else:
                print("Студент не найден.")
        elif choice == "4":
            name = input("Введите имя: ")
            if remove_student(students, name):
                print("Студент удалён.")
            else:
                print("Студент не найден.")
        elif choice == "5":
            print("Завершение работы.")
            break
        else:
            print("Неверный выбор.")

if __name__ == "__main__":
    main()