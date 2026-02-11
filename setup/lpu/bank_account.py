balance = 50000
pin = "2525"
transactions = []

print("Welcome to Sbi ATM")

entered_pin = input("Enter your PIN: ")

if entered_pin != pin:
    print("Incorrect PIN")
else:
    while True:

        print("\n1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Change PIN")
        print("5. Transaction History")
        print("6. Exit")

        choice = input("Enter choice: ")

        
        if choice == "1":
            amount = float(input("Enter the deposit amount: "))

            if amount > 0:
                balance += amount
                transactions.append(f"Deposited: ₹{amount}")
                print("Deposit is successful")
            else:
                print("Invalid amount value")

        
        elif choice == "2":
            amount = float(input("Enter the withdrawal amount: "))

            if amount <= 0:
                print(" you have entered Invalid amount")

            elif amount % 100 != 0:
                print("Please enter amount in multiples of 100 only")

            elif amount > balance:
                print("Insufficient balance")

            else:
                balance -= amount
                transactions.append(f"Withdrawn: ₹{amount}")
                print("Please collect your cash")

        
        elif choice == "3":
            print("Current Balance: ₹", balance)

        
        elif choice == "4":
            old_pin = input("Enter old PIN: ")

            if old_pin == pin:
                new_pin = input("Enter new PIN: ")
                pin = new_pin
                transactions.append("PIN Changed")
                print("PIN updated successfully")
            else:
                print("Wrong PIN")

       
        elif choice == "5":

            if len(transactions) == 0:
                print("No transactions yet")

            else:
                print("\nTransaction History:")

                for i in range(len(transactions)):
                    print(i + 1, ".", transactions[i])

        elif choice == "6":
            print("Thank you for using ATM")
            break

        else:
            print("Invalid choice")