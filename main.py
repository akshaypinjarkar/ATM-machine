class Account:
    def __init__(self, account_no, name, pin, balance, bank):
        self.account_no = account_no
        self.name = name
        self.pin = pin
        self.balance = balance
        self.bank = bank

    def check_balance(self):
        print(f"\nAvailable Balance : ₹{self.balance}")

    def deposit(self, amount):
        self.balance += amount
        print(f"₹{amount} deposited successfully.")
        print(f"Current Balance : ₹{self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient Balance.")
        else:
            self.balance -= amount
            print(f"Please collect your cash : ₹{amount}")
            print(f"Remaining Balance : ₹{self.balance}")

    def change_pin(self):
        old_pin = input("Enter Old PIN : ")

        if old_pin == self.pin:
            new_pin = input("Enter New PIN : ")
            self.pin = new_pin
            print("PIN changed successfully.")
        else:
            print("Incorrect PIN.")


class ATM:

    def __init__(self):
        self.accounts = {}

        # Dummy Accounts
        self.accounts["1001"] = Account("1001", "Akshay", "1234", 50000, "SBI")
        self.accounts["1002"] = Account("1002", "Rahul", "4321", 25000, "HDFC")
        self.accounts["1003"] = Account("1003", "Sneha", "1111", 80000, "ICICI")

    def create_account(self):
        print("\n------ Create Account ------")

        account_no = input("Enter Account Number : ")

        if account_no in self.accounts:
            print("Account already exists.")
            return

        name = input("Enter Name : ")
        pin = input("Create 4-digit PIN : ")
        balance = float(input("Enter Initial Deposit : "))
        bank = input("Enter Bank Name (SBI/HDFC/ICICI) : ").upper()

        self.accounts[account_no] = Account(account_no, name, pin, balance, bank)

        print("\nAccount Created Successfully.")

    def login(self):

        account_no = input("\nEnter Account Number : ")

        if account_no not in self.accounts:
            print("\nAccount does not exist.")
            choice = input("Do you want to create an account? (yes/no): ").lower()

            if choice == "yes":
                self.create_account()

            return

        account = self.accounts[account_no]

        pin = input("Enter PIN : ")

        if pin != account.pin:
            print("Invalid PIN.")
            return

        print(f"\nWelcome {account.name}")

        while True:

            print("\n========= ATM MENU =========")
            print("1. Balance Inquiry")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Change PIN")
            print("5. Exit")

            choice = input("Enter Choice : ")

            if choice == "1":
                account.check_balance()

            elif choice == "2":
                amount = float(input("Enter Deposit Amount : "))
                account.deposit(amount)

            elif choice == "3":
                amount = float(input("Enter Withdrawal Amount : "))
                account.withdraw(amount)

            elif choice == "4":
                account.change_pin()

            elif choice == "5":

                if account.bank == "SBI":
                    print("\nThank you for banking with SBI.")

                elif account.bank == "HDFC":
                    print("\nThank you for banking with HDFC Bank.")

                elif account.bank == "ICICI":
                    print("\nThank you for banking with ICICI Bank.")

                else:
                    print("\nThank you for using our ATM.")

                break

            else:
                print("Invalid Choice.")


atm = ATM()

while True:

    print("\n==============================")
    print("      ATM MACHINE")
    print("==============================")
    print("1. Login")
    print("2. Create Account")
    print("3. Exit")

    option = input("Enter Choice : ")

    if option == "1":
        atm.login()

    elif option == "2":
        atm.create_account()

    elif option == "3":
        print("\nThank You!")
        break

    else:
        print("Invalid Choice.")