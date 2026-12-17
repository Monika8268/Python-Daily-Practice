#using _init_(constructor) keywords
#studet details

class stu:
    def __init__(self, name, age, group):
        self.name = name
        self.Age = age
        self.group = group
        
    def grp(self):
        print(f" {self.name} who's age is {self.Age} is in the {self.group} group") 
        
a1 = stu("Rithvik", 18, "Red")
a2 = stu("Adhira", 19, "Yellow")  

a1.grp()
a2.grp()        

#Area of Rectangle

class rectangle:
    def __init__(self, breadth, length):
        self.breadth = breadth
        self.length = length
        
    def area(self):
        print(f"Area is {self.breadth * self.length} for the land with l = {self.length} and b = {self.breadth}")
            
b1 = rectangle(100,120)
b2 = rectangle(30,45)

b1.area()
b2.area()            