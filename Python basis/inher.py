#inhertitance

#single inher..

class dog:
    
    def eat(self):
        print("Dog is eating")
        
class animal(dog):
    
    def bark(self):
        print("Dog is barking")     
        
s1 = animal()

s1.eat()
s1.bark()  

#multi level

class Grandfather:

    def house(self):
        print("Grandfather has a house")


class Father(Grandfather):

    def car(self):
        print("Father has a car")


class Son(Father):

    def bike(self):
        print("Son has a bike")


son1 = Son()

son1.house()
son1.car()
son1.bike()       

#multiple

class Father:

    def skills1(self):
        print("Programming")


class Mother:

    def skills2(self):
        print("Communication")


class Child(Father, Mother):

    def skills3(self):
        print("Problem solving")


child1 = Child()

child1.skills1()
child1.skills2()
child1.skills3()  