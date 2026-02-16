class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if isinstance(grade, (int, float)) and 1 <= grade <= 10:
            if course in self.courses_attached and course in student.courses_in_progress:
                if course in student.grades:
                    student.grades[course].append(grade)
                else:
                    student.grades[course] = [grade]
            else:
                return print('Ошибка')
        else:
            return print('Ошибка')

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(grade, (int, float)) and 1 <= grade <= 10:
            if isinstance(lecturer, Lecturer):
                if course in self.courses_in_progress and course in lecturer.courses_attached:
                    if course in lecturer.grades:
                        lecturer.grades[course].append(grade)
                    else:
                        lecturer.grades[course] = [grade]
                else:
                    return print('Ошибка')
            else:
                return print('Ошибка')
        else:
            return print('Ошибка')

    def average_grade(self):
        if not self.grades:
            return 0
        all_grades = []
        for grades in self.grades.values():
            all_grades.extend(grades)
        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __str__(self):
        avg = self.average_grade()
        courses_in_progress_str = ', '.join(self.courses_in_progress)
        finished_courses_str = ', '.join(self.finished_courses)
        return (f'Имя: {self.name}\n'
                f'Фамилия: {self.surname}\n'
                f'Средняя оценка за домашние задания: {avg}\n'
                f'Курсы в процессе изучения: {courses_in_progress_str}\n'
                f'Завершенные курсы: {finished_courses_str}')

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() <= other.average_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() == other.average_grade()

def average_students_grade(students, course):
    all_grades = []
    for student in students:
        if course in student.grades:
            all_grades.extend(student.grades[course])
    return sum(all_grades) / len(all_grades) if all_grades else 0

def average_lecturers_grade(lecturers, course):
    all_grades = []
    for lecturer in lecturers:
        if course in lecturer.grades:
            all_grades.extend(lecturer.grades[course])
    return sum(all_grades) / len(all_grades) if all_grades else 0

student1 = Student('Алёхина', 'Ольга', 'Ж')
student2 = Student('Петров', 'Иван', 'М')
lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Сергей', 'Сергеев')
reviewer1 = Reviewer('Пётр', 'Петров')
reviewer2 = Reviewer('Анна', 'Сидорова')

student1.courses_in_progress += ['Python', 'Java']
student2.courses_in_progress += ['Python']
lecturer1.courses_attached += ['Python', 'C++']
lecturer2.courses_attached += ['Python', 'JavaScript']
reviewer1.courses_attached += ['Python', 'C++']
reviewer2.courses_attached += ['Python']

reviewer1.rate_hw(student1, 'Python', 8)
reviewer1.rate_hw(student1, 'Python', 9)
reviewer2.rate_hw(student2, 'Python', 10)

student1.rate_lecture(lecturer1, 'Python', 9)
student1.rate_lecture(lecturer1, 'Python', 8)
student2.rate_lecture(lecturer2, 'Python', 10)

print('=== Студенты ===')
print(student1)
print()
print(student2)
print()
print('=== Лекторы ===')
print(lecturer1)
print()
print(lecturer2)
print()
print('=== Ревьюеры ===')
print(reviewer1)
print()
print(reviewer2)
print()

print('=== Сравнение студентов ===')
print(f'student1 < student2: {student1 < student2}')
print(f'student1 == student2: {student1 == student2}')
print()

print('=== Средние оценки по курсу Python ===')
students_avg = average_students_grade([student1, student2], 'Python')
lecturers_avg = average_lecturers_grade([lecturer1, lecturer2], 'Python')
print(f'Средняя оценка студентов по Python: {students_avg}')
print(f'Средняя оценка лекторов по Python: {lecturers_avg}')