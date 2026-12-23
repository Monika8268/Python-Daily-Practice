#Atm money withdra   

balance = 10000

try:
    amount = float(input("Enter withdrawal amount: "))

    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    if amount > balance:
        raise ValueError("Insufficient balance.")

    balance = balance - amount

except ValueError as e:
    print("Error:", e)

else:
    print("Withdrawal successful!")
    print("Withdrawn amount:", amount)
    print("Remaining balance:", balance)

finally:
    print("Thank you for using our ATM.")
