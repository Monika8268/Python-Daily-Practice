#creating obj and passing arguments
#student details

class student:
    def stud(self, name, age):
        print("Name:", name)
        print("Age:", age)

s1 = student()
s1.stud("Akinom", 20)      

#more obj with dif attributes  

class flowers:
    def person(self, name, floral_name):
        print(f"{name} likes {floral_name}")
        
f1 = flowers()
f2 = flowers()
f3 = flowers()

f1.person("Akin", "Jasmine")   
f2.person("Thara", "Rose")
f3.person("Govin", "Lily")

#Calculator

class calc:
    
    def addition(self, a, b):
        print(f"Addition of {a},{b} is:", a + b)
        
a1 = calc()
a2 = calc()
a3 = calc()

a1.addition(25,34)        
a1.addition(85,34)
a1.addition(25,74)