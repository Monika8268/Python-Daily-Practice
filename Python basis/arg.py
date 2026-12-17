#passing arguments for both constructor and methoss

#Discount calculation

class offer:
    def __init__(self,product,price):
        self.name = product
        self.price = price
        
    def discount(self, percentage):
        dis_amt = self.price * percentage / 100
        final_amt = self.price - dis_amt
        
        print("Name of the product:", self.name)
        print("Cost price:", self.price)
        print("Dicounted final price:", final_amt)
            
c1 = offer("Laptop",50000)
c2 = offer("Ipad",45000)  

c1.discount(25) 
c2.discount(30)         

#Mark calculation

class calc:
    def __init__(self,name, section):
        self.name = name
        self.section = section
        
    def Marks(self, mark1, mark2, mark3):
        Total = mark1 + mark2 + mark3
        Average =round(Total / 3)
        
        print(f"{self.name} from {self.section} has:")
        print(f"Total: {Total}")
        print(f"Average Percentage: {Average}")
        
d1 = calc("Anil", "A")
d2 = calc("sunil", "B")

print("Enter Anil's mark:")
mark1 = int(input("Enter Mark 1:"))
mark2 = int(input("Enter Mark 2:"))
mark3 = int(input("Enter Mark 3:"))

d1.Marks(mark1, mark2, mark3)

print("Enter Sumil's mark:")
mark1 = int(input("Enter Mark 1:"))
mark2 = int(input("Enter Mark 2:"))
mark3 = int(input("Enter Mark 3:"))

d2.Marks(mark1, mark2, mark3)        
        