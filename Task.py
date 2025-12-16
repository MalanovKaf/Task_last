from peewee import PrimaryKeyField, CharField, IntegerField, Model, ForeignKeyField, DateField, CompositeKey, \
    OperationalError, SqliteDatabase
from datetime import date
db = SqliteDatabase('vuz.db')

class BaseModel(Model):
    class Meta:
        database = db


class Student(BaseModel):
    """Создание модели данных для Student"""
    id = PrimaryKeyField()
    name = CharField()
    surname = CharField()
    course = IntegerField()
    age = IntegerField()
    city = CharField()


class Course(BaseModel):
    """Создание модели данных для Course"""
    id = PrimaryKeyField()
    name = CharField()
    time_start = DateField()
    time_stop = DateField()


class Student_Course(BaseModel):
    """Создание модели данных для Student_Course"""
    student = ForeignKeyField(Student, backref='courses')
    course = ForeignKeyField(Course, backref='students')

    class Meta:
        primary_key = CompositeKey('student', 'course')


def create_database():
    """Функция создания таблиц"""
    try:
        db.connect()
        db.create_tables([Student, Course, Student_Course])
        print("Таблицы успешно созданы!")
    except Exception as error:
        print("Ошибка при создании таблиц", error)


def tables_change():
    """Заполнение таблиц исходными данными"""
    try:
        Student.delete().execute()  # Очищение таблиц перед заполнением
        Course.delete().execute()
        Student_Course.delete().execute()

        student_1 = Student.create(name='Max', surname='Brooks', course=1, age=24, city='Spb')
        student_2 = Student.create(name='Jhon', surname='Stones', course=1, age=15, city='Spb')
        student_3 = Student.create(name='Andy', surname='Wings', course=2, age=45, city='Manchester')
        student_4 = Student.create(name='Kate', surname='Brooks', course=2, age=34, city='Spb')

        course_1 = Course.create(name='python', time_start=date(2021, 7, 21), time_stop=date(2021, 8, 21))
        course_2 = Course.create(name='java', time_start=date(2021, 7, 13), time_stop=date(2021, 8, 16))

        Student_Course.create(student=student_1, course=course_1)
        Student_Course.create(student=student_2, course=course_1)
        Student_Course.create(student=student_3, course=course_1)
        Student_Course.create(student=student_4, course=course_2)

        print("Данные успешно добавлены!")
    except Exception as error:
        print("Ошибка при заполнении данных", error)


def exercise_1():
    """Функция для отыскания людей с возрастом больше 30"""
    try:
        query = Student.select().where(Student.age > 30)
        print("Студенты старше 30 лет:")
        for student in query:
            print(f"{student.name} {student.surname} - {student.age} лет")
    except Exception as error:
        print("Ошибка запроса", error)


def exercise_2():
    """Функция для отыскания студентов, которые проходят курс по python."""
    try:
        query = (Student
                 .select()
                 .join(Student_Course)
                 .join(Course)
                 .where(Course.name == 'python'))
        print("Студенты на курсе Python:")
        for student in query:
            print(f"{student.name} {student.surname}")
    except Exception as error:
        print("Ошибка запроса", error)


def exercise_3():
    """Функция для отыскания студентов, которые проходят курс по python и из Spb."""
    try:
        query = (Student
                 .select()
                 .join(Student_Course)
                 .join(Course)
                 .where((Course.name == 'python') & (Student.city == 'Spb')))
        print("Студенты из Spb на курсе Python:")
        for student in query:
            print(f"{student.name} {student.surname} - {student.city}")
    except Exception as error:
        print("Ошибка запроса", error)


def execute_query(query, fetch=False):
    """
    Выполняет произвольный SQL запрос к базе данных.
    """
    try:
        cursor = db.execute_sql(query)
        if fetch:
            return cursor.fetchall()
        return None
    except OperationalError as error:
        print("Ошибка запроса", error)
        return None

