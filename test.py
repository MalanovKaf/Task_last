from Task import *


def test__student_attributes():
    """Тест атрибутов студентов"""
    students = list(Student.select())
    assert len(students) == 4
    max_student = Student.get(Student.name == 'Max', Student.surname == 'Brooks')
    assert max_student is not None
    assert max_student.age == 24
    assert max_student.city == 'Spb'


def test_course_attributes():
    """Тест атрибутов курсов"""
    python_course = Course.get(Course.name == 'python')
    assert python_course is not None
    expected_start = date(2021, 7, 21)
    expected_stop = date(2021, 8, 21)
    assert python_course.time_start == expected_start
    assert python_course.time_stop == expected_stop


def test_exercise_1_age_over_30():
    """Тест функции exercise_1 (возраст > 30)"""
    old_students_query = Student.select().where(Student.age > 30)
    old_students_count = old_students_query.count()
    assert old_students_count == 2
if __name__=="__main__":
    test__student_attributes()
    test_course_attributes()
    test_exercise_1_age_over_30()

