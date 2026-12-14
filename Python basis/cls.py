#simple obj call
class Student:
    name = "Monika"
    age = 20

s1 = Student()

print(s1.name)
print(s1.age)

#multiple obj
class Student:
    name = "Monika"
    department = "CSE"

s1 = Student()
s2 = Student()

print(s1.name)
print(s2.department)

#dif attribute
class Car:
    brand = "BMW"
    color = "Black"
    price = 5000000

car1 = Car()

print(car1.brand)
print(car1.color)
print(car1.price)

#methods
class Student:

    def display(self):
        print("Welcome to Python OOP")

s1 = Student()

s1.display()

#multiple stmt
class Student:

    def display(self):
        print("Student Details")
        print("Name: Monika")
        print("Department: CSE")
        print("Year: Final Year")

s1 = Student()
s1.display()

#parameters
class Calculator:

    def add(self, a, b):
        print("Addition:", a + b)

calc = Calculator()

calc.add(10, 20)
calc.add(50, 30)