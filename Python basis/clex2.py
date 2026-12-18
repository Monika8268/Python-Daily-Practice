#Emp salary calculation

class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_bonus(self):
        return self.salary * 0.10

    def calculate_total_salary(self):
        return self.salary + self.calculate_bonus()

    def display(self):
        print("Employee:", self.name)
        print("Basic Salary:", self.salary)
        print("Bonus:", self.calculate_bonus())
        print("Total Salary:", self.calculate_total_salary())


e1 = Employee("Monika", 30000)

e1.display()