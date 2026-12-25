#inher with constructor

class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_person(self):
        print("Name:", self.name)
        print("Age:", self.age)


class Student(Person):

    def __init__(self, name, age, roll_no):
        super().__init__(name, age)
        self.roll_no = roll_no

    def display_student(self):
        self.display_person()
        print("Roll Number:", self.roll_no)


s1 = Student("Aki", 20, 101)

s1.display_student()