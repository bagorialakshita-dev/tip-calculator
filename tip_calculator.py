try:
    bill = float(input("Bill amount: "))
    percentage = float(input("Tip percentage: "))
    if bill < 0 or percentage < 0:
        print("Enter amounts of zero or more.")
    else:
        tip = bill * percentage / 100
        print(f"Tip: {tip:.2f}")
        print(f"Total: {bill + tip:.2f}")
except ValueError:
    print("Please enter numbers, such as 100 and 15.")
