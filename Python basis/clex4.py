#stu mgmt
class Student:

    def __init__(self, name, roll_no, dept):
        self.name = name
        self.roll = roll_no
        self.dept = dept
   
    def marks(self):
        self.mark1 = int(input("Enter mark 1: "))
        self.mark2 = int(input("Enter mark 2: "))
        self.mark3 = int(input("Enter mark 3: "))
   
    def total(self):
        self.Total = self.mark1 + self.mark2 + self.mark3
        return self.Total
    
    def avg(self):
        self.average = self.total() / 3
        return self.average
    
    def grade(self):
        if self.average >= 90:
            Grade = "A"
        elif self.average >= 80:
            Grade = "B"
        elif self.average >= 70:
            Grade = "C"
        elif self.average >= 60:
            Grade = "D"
        else:
            Grade = "F"

        return Grade
  
    def display(self):
        self.avg()
       
        print("Name:", self.name)
        print("Roll No:", self.roll)
        print("Department:", self.dept)
        print("Total Marks:", self.Total)
        print("Average:", self.average)
        print("Grade:", self.grade())

s1 = Student("Anil", 101, "CSE")
s2 = Student("Sunil", 102, "IT")

print("\nEnter Anil's Marks:")
s1.marks()
s1.display()

print("\nEnter Sunil's Marks:")
s2.marks()
s2.display()

        
    