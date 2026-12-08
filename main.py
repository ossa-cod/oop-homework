"""Homework: inheritance, encapsulation and polymorphism."""


class Student:
    """Represent a student."""

    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def add_courses(self, course_name):
        """Add a finished course."""
        self.finished_courses.append(course_name)

    def rate_lecture(self, lecturer, course, grade):
        """Rate a lecturer's lecture."""
        if (
            isinstance(lecturer, Lecturer)
            and course in self.courses_in_progress
            and course in lecturer.courses_attached
            and 1 <= grade <= 10
        ):
            if course in lecturer.grades:
                lecturer.grades[course].append(grade)
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def average_grade(self):
        """Calculate the average homework grade."""
        all_grades = []

        for grades in self.grades.values():
            all_grades.extend(grades)

        if all_grades:
            return sum(all_grades) / len(all_grades)

        return 0

    def __str__(self):
        """Return student information."""
        return (
            f'Имя: {self.name}\n'
            f'Фамилия: {self.surname}\n'
            f'Средняя оценка за домашние задания: '
            f'{self.average_grade()}\n'
            f'Курсы в процессе изучения: '
            f'{", ".join(self.courses_in_progress)}\n'
            f'Завершенные курсы: '
            f'{", ".join(self.finished_courses)}'
        )

    def __lt__(self, other):
        """Compare students using less than."""
        if not isinstance(other, Student):
            return NotImplemented

        return self.average_grade() < other.average_grade()

    def __gt__(self, other):
        """Compare students using greater than."""
        if not isinstance(other, Student):
            return NotImplemented

        return self.average_grade() > other.average_grade()

    def __eq__(self, other):
        """Compare students using equality."""
        if not isinstance(other, Student):
            return NotImplemented

        return self.average_grade() == other.average_grade()


class Mentor:
    """Represent a mentor."""

    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        """Return mentor information."""
        return f'Имя: {self.name}\nФамилия: {self.surname}'


class Lecturer(Mentor):
    """Represent a lecturer."""

    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average_grade(self):
        """Calculate the average lecture grade."""
        all_grades = []

        for grades in self.grades.values():
            all_grades.extend(grades)

        if all_grades:
            return sum(all_grades) / len(all_grades)

        return 0

    def __str__(self):
        """Return lecturer information."""
        return (
            f'{super().__str__()}\n'
            f'Средняя оценка за лекции: {self.average_grade()}'
        )

    def __lt__(self, other):
        """Compare lecturers using less than."""
        if not isinstance(other, Lecturer):
            return NotImplemented

        return self.average_grade() < other.average_grade()

    def __gt__(self, other):
        """Compare lecturers using greater than."""
        if not isinstance(other, Lecturer):
            return NotImplemented

        return self.average_grade() > other.average_grade()

    def __eq__(self, other):
        """Compare lecturers using equality."""
        if not isinstance(other, Lecturer):
            return NotImplemented

        return self.average_grade() == other.average_grade()


class Reviewer(Mentor):
    """Represent a reviewer."""

    def rate_hw(self, student, course, grade):
        """Rate a student's homework."""
        if (
            isinstance(student, Student)
            and course in self.courses_attached
            and course in student.courses_in_progress
            and 1 <= grade <= 10
        ):
            if course in student.grades:
                student.grades[course].append(grade)
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'


def average_student_grade(students, course):
    """Calculate the average student grade for a course."""
    all_grades = []

    for student in students:
        if course in student.grades:
            all_grades.extend(student.grades[course])

    if all_grades:
        return sum(all_grades) / len(all_grades)

    return 0


def average_lecturer_grade(lecturers, course):
    """Calculate the average lecturer grade for a course."""
    all_grades = []

    for lecturer in lecturers:
        if course in lecturer.grades:
            all_grades.extend(lecturer.grades[course])

    if all_grades:
        return sum(all_grades) / len(all_grades)

    return 0


def main():
    """Demonstrate and check the homework solution."""
    student = Student('Оссама', 'Халайем', 'М')
    student2 = Student('Анна', 'Смирнова', 'Ж')
    lecturer = Lecturer('Иван', 'Иванов')
    lecturer2 = Lecturer('Алексей', 'Соколов')
    reviewer = Reviewer('Пётр', 'Петров')
    reviewer2 = Reviewer('Мария', 'Волкова')
    mentor = Mentor('Сергей', 'Козлов')
    mentor2 = Mentor('Елена', 'Морозова')

    # Check inheritance before assigning courses.
    assert isinstance(lecturer, Mentor)
    assert isinstance(reviewer, Mentor)
    assert lecturer.courses_attached == reviewer.courses_attached == []
    assert student.average_grade() == lecturer.average_grade() == 0
    assert hasattr(reviewer, 'rate_hw')
    assert not hasattr(lecturer, 'rate_hw')
    assert not hasattr(mentor, 'rate_hw')

    student.courses_in_progress += ['Python', 'Git', 'Java']
    student2.courses_in_progress += ['Python', 'Git']
    student.add_courses('Введение в программирование')
    student2.add_courses('Введение в программирование')
    reviewer.courses_attached.append('Python')
    reviewer2.courses_attached += ['Python', 'Git']
    lecturer.courses_attached += ['Python', 'C++', 'Git']
    lecturer2.courses_attached += ['Python', 'Git']

    # Assign homework grades.
    for grade in [10, 8, 9]:
        reviewer.rate_hw(student, 'Python', grade)
    for grade in [7, 8, 9]:
        reviewer.rate_hw(student2, 'Python', grade)
    for grade in [10, 8]:
        reviewer2.rate_hw(student, 'Git', grade)
    for grade in [9, 7]:
        reviewer2.rate_hw(student2, 'Git', grade)

    # Assign lecture grades.
    student.rate_lecture(lecturer, 'Python', 7)
    student.rate_lecture(lecturer2, 'Python', 9)
    student2.rate_lecture(lecturer2, 'Python', 9)
    student.rate_lecture(lecturer, 'Git', 8)
    student2.rate_lecture(lecturer, 'Git', 10)
    student.rate_lecture(lecturer2, 'Git', 9)
    student2.rate_lecture(lecturer2, 'Git', 7)

    # Check invalid requests and unchanged grades.
    assert reviewer.rate_hw(student, 'Java', 7) == 'Ошибка'
    assert reviewer.rate_hw(student, 'Git', 8) == 'Ошибка'
    assert reviewer.rate_hw(student, 'Python', 15) == 'Ошибка'
    assert reviewer.rate_hw(lecturer, 'Python', 8) == 'Ошибка'
    assert student.rate_lecture(lecturer, 'Java', 8) == 'Ошибка'
    assert student.rate_lecture(lecturer, 'C++', 8) == 'Ошибка'
    assert student.rate_lecture(reviewer, 'Python', 6) == 'Ошибка'
    assert student.rate_lecture(lecturer, 'Python', 15) == 'Ошибка'
    assert student.grades == {'Python': [10, 8, 9], 'Git': [10, 8]}
    assert lecturer.grades == {'Python': [7], 'Git': [8, 10]}

    print('Информация об участниках:')
    for person in [mentor, mentor2, reviewer, reviewer2,
                   lecturer, lecturer2, student, student2]:
        print(person)
        print()

    print('Сравнение студентов:')
    print(student > student2, student < student2, student == student2)
    assert student > student2
    assert student2 < student
    assert not student == student2

    print('Сравнение лекторов:')
    print(lecturer > lecturer2, lecturer < lecturer2, lecturer == lecturer2)
    assert lecturer < lecturer2
    assert lecturer2 > lecturer
    assert not lecturer == lecturer2

    students = [student, student2]
    lecturers = [lecturer, lecturer2]
    print('Средние оценки по курсам:')
    for course in ['Python', 'Git', 'Java']:
        print(f'{course}:')
        print(f'  Студенты: {average_student_grade(students, course):.2f}')
        print(f'  Лекторы: {average_lecturer_grade(lecturers, course):.2f}')

    assert average_student_grade(students, 'Python') == 8.5
    assert average_student_grade(students, 'Git') == 8.5
    assert average_student_grade(students, 'Java') == 0
    assert average_lecturer_grade(lecturers, 'Python') == 25 / 3
    assert average_lecturer_grade(lecturers, 'Git') == 8.5
    assert average_lecturer_grade(lecturers, 'Java') == 0

    # Check equality using temporary objects.
    test_student1 = Student('Максим', 'Орлов', 'М')
    test_student2 = Student('Ольга', 'Соколова', 'Ж')
    test_student1.courses_in_progress.append('Python')
    test_student2.courses_in_progress.append('Python')
    reviewer.rate_hw(test_student1, 'Python', 10)
    reviewer.rate_hw(test_student1, 'Python', 8)
    reviewer.rate_hw(test_student2, 'Python', 9)
    reviewer.rate_hw(test_student2, 'Python', 9)
    assert test_student1 == test_student2

    test_lecturer1 = Lecturer('Андрей', 'Волков')
    test_lecturer2 = Lecturer('Дмитрий', 'Орлов')
    test_lecturer1.courses_attached.append('Python')
    test_lecturer2.courses_attached.append('Python')
    student.rate_lecture(test_lecturer1, 'Python', 8)
    student.rate_lecture(test_lecturer2, 'Python', 8)
    assert test_lecturer1 == test_lecturer2
    print('Все проверки успешно пройдены.')


if __name__ == '__main__':
    main()
