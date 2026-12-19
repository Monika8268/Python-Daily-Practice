#ATM simulation

class Atm:
    
    def __init__(self, balance, name, pin):
        self.balance = balance
        self.pin = pin
        self.name = name
        
    def check_bal(self):
        print("Available Balance:", self.balance)
        
    def deposit(self):
        amount = int(input("Enter the Deposit amount:"))
        
        if (amount >= 0):
            self.balance += amount
            print("Deposited amount:",amount)    
        else:
            print("Invalid amount")
            
    def withdraw(self):
        amount = int(input("Enter the Withdraw amount:"))
        
        if amount <= 0:
            print("Invalid amount")
        elif amount <= self.balance:
            self.balance -= amount
            print("Withdrawal successful")
        else:
            print("Insufficient balance")
                
    def menu(self):
        entered_pin = input("Enter PIN: ")

        if entered_pin != self.pin:
            print("Incorrect PIN")
            return

        while True:
            print("\n1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.check_bal()

            elif choice == "2":
                self.deposit()

            elif choice == "3":
                self.withdraw()

            elif choice == "4":
                print("Thank you!")
                break

            else:
                print("Invalid choice")


a1 = Atm( 10000,"Akinom","1234" )

a1.menu()
