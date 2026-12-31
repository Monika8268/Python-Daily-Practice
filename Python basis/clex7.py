#bill calc

class Billing:
    
    def __init__(self):
        self.products = []
        self.total = 0
        
    def product(self):
        x = int(input("Enter total items:"))
        for n in range(x):
            name = input("Enter product name:")
            price = int(input("Enter cost:"))
            
            self.products.append((name,price))
            
    def bill(self):
        for name, price in self.products:
            print(name, ":", price)  
            self.total += price
            
            print("Total amount:", self.total)
a1 = Billing()
a1.product()
a1.bill()                  
            
        
        