#Bank accoundt managing

class Bankacc:
    
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        
    def deposit(self, amount):
        self.balance += amount
        print("Amount deposited:", amount)    
            
    def withdraw(self, amount):
         if amount <= self.balance:
             self.balance -= amount
             print("Amount withdrawed:", amount)
         else:  
             print("Insufficient balance")  
             
    def user(self):
        print("Account holder name:", self.name)
        print("Balance:", self.balance)   
        
account = Bankacc("Akinom", 5000)           

account.deposit(3000)
account.withdraw(1000)
account.user()