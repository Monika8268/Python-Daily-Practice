#Error handling
#voting
try:
    age = int(input("Enter your age: "))

    if age < 0:
        raise ValueError("Age cannot be negative.")

except ValueError as e:
    print("Error:", e)

else:
    if age >= 18:
        print("Eligible to vote.")
    else:
        print("Not eligible to vote.")

finally:
    print("Age verification completed.")
    
