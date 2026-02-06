class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def __str__(self):
        self.in_progress = ', '.join(self.courses_in_progress)
        self.finished = ', '.join(self.finished_courses)
        return f'Имя: {self.name}\n' \
               f'Фамилия: {self.surname}\n' \
               f'Средняя оценка за домашние задания: {self.avg_grade()}\n' \
               f'Курсы в процессе изучений: {self.in_progress}\n' \
               f'Завершенные курсы: {self.finished}'

    def avg_grade(self):
        all_grades = []
        for grades in self.grades.values():
            all_grades.extend(grades)
        if len(all_grades) == 0:
            return 0
        else:
            return sum(all_grades) / len(all_grades)

    def rate_lecture(self, lecturer, course, grade):
        if (isinstance(lecturer, Lecturer) and course in self.courses_in_progress
        and course in lecturer.courses_attached and (1 <= grade <= 10)):
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            print('Ошибка')

    def __le__(self, other):
        if isinstance(other, Student):
            return self.avg_grade() <= other.avg_grade()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Student):
            return self.avg_grade() > other.avg_grade()
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Student):
            return self.avg_grade() >= other.avg_grade()
        return NotImplemented

    def __ne__(self, other):
        if isinstance(other, Student):
            return self.avg_grade() != other.avg_grade()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Student):
            return self.avg_grade() == other.avg_grade()
        return NotImplemented


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def avg_grade(self):
        all_grades = []
        for grades in self.grades.values():
            all_grades.extend(grades)
        if len(all_grades) == 0:
            return 0
        else:
            return sum(all_grades) / len(all_grades)

    def __str__(self):
        return f'Имя: {self.name}\n' \
               f'Фамилия: {self.surname}\n' \
               f'Средняя оценка за лекцию: {self.avg_grade()}'

    def __lt__(self, other):
        if isinstance(other, Lecturer):
            return self.avg_grade() < other.avg_grade()
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Lecturer):
            return self.avg_grade() <= other.avg_grade()
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Lecturer):
            return self.avg_grade() > other.avg_grade()
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Lecturer):
            return self.avg_grade() >= other.avg_grade()
        return NotImplemented

    def __ne__(self, other):
        if isinstance(other, Lecturer):
            return self.avg_grade() != other.avg_grade()
        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self.avg_grade() == other.avg_grade()
        return NotImplemented


class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def __str__(self):
        return f'Имя: {self.name}\n' \
               f'Фамилия: {self.surname}'

    def rate_hw(self, student, course, grade):
        if (isinstance(student, Student) and course in self.courses_attached
                and course in student.courses_in_progress and (1 <= grade <= 10)):
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            print('Ошибка')


lecturer1 = Lecturer('Иван', 'Иванов')
lecturer2 = Lecturer('Сергей', 'Сергеев')
reviewer1 = Reviewer('Дмитрий', 'Дмитриев')
reviewer2 = Reviewer('Николай', 'Николаев')
student1 = Student('Андрей', 'Егоров', 'М')
student2 = Student('Егор', 'Андреев', 'ЖМЖ')
student1.courses_in_progress += ['Python', 'Java', 'C++']
student2.courses_in_progress += ['Python', 'Java', 'C++']
lecturer1.courses_attached += ['Python', 'C++']
lecturer2.courses_attached += ['Python', 'C++']
reviewer1.courses_attached += ['C++', 'Java']
reviewer2.courses_attached += ['Python', 'C++', 'Java']
reviewer1.rate_hw(student1, 'Java', 8)
reviewer2.rate_hw(student2, 'Java', 7)
student1.rate_lecture(lecturer1, 'Python', 3)
student2.rate_lecture(lecturer2, 'Python', 2)


def avg_course_grade(student_list, course):
    grades = []
    for student in student_list:
        if isinstance(student, Student) and course in student.courses_in_progress and course in student.grades:
            grades.extend(student.grades[course])
    if grades:
        return sum(grades) / len(grades)
    else:
        return 'Оценок пока нет'


def avg_lection_grade(lecturer_list, course):
    grades = []
    for lecturer in lecturer_list:
        if (isinstance(lecturer, Lecturer) and course in lecturer.courses_attached
                and course in lecturer.grades):
            grades.extend(lecturer.grades[course])
    if grades:
        return sum(grades) / len(grades)
    else:
        return 'Оценок пока нет'


print(student1)

print(lecturer2)

print(reviewer1)

print(avg_lection_grade([lecturer2, lecturer1], 'Python'))

print(avg_course_grade([student1, student2], 'Java'))

print(lecturer1 <= lecturer2)

print(student2 <= student1)


