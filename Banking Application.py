# Banking Application

balance = 0

print("===================================")
print("      Welcome to Tej's Bank.....!!")
print("===================================")

while True:
    print("""
1. Deposit
2. Withdraw
3. Balance
4. Exit
""")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        amount = float(input("Enter amount to deposit: ₹"))
        if amount > 0:
            balance += amount
            print(f"₹{amount} deposited successfully.")
        else:
            print("Invalid amount!")

    elif choice == 2:
        amount = float(input("Enter amount to withdraw: ₹"))
        if amount <= 0:
            print("Invalid amount!")
        elif amount > balance:
            print("Insufficient balance!")
        else:
            balance -= amount
            print(f"₹{amount} withdrawn successfully.")

    elif choice == 3:
        print(f"Your current balance is: ₹{balance}")

    elif choice == 4:
        print("Thank you for banking with Tej's Bank!")
        break

    else:
        print("Invalid choice! Please try again.")