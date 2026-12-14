class Bank:
    def __init__(self):
        self.balance = 0

    def deposit(self):
        amount = float(input("Enter Deposit Amount: "))
        self.balance += amount
        print("Amount Deposited Successfully")

    def withdraw(self):
        amount = float(input("Enter Withdraw Amount: "))
        if amount <= self.balance:
            self.balance -= amount
            print("Amount Withdrawn Successfully")
        else:
            print("Insufficient Balance")

    def display(self):
        print("Current Balance:", self.balance)

# Main Program
b = Bank()

while True:
    print("\n1.Deposit 2.Withdraw 3.Display 4.Exit")
    choice = int(input("Enter Choice: "))

    if choice == 1:
        b.deposit()
    elif choice == 2:
        b.withdraw()
    elif choice == 3:
        b.display()
    elif choice == 4:
        break
    else:
        print("Invalid Choice")