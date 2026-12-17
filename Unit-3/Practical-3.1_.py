# Multi-Account Banking Application
# Classes, Constructors, Encapsulation & Class Variables

class BankAccount:
    total_accounts = 0
    interest_rate = 5.0

    def __init__(self, acc_no, name, balance=0):
        self.__balance = balance
        self._acc_no = acc_no
        self.name = name
        self.history = []
        BankAccount.total_accounts += 1

    def deposit(self, amt):
        if amt > 0:
            self.__balance += amt
            self.history.append("Deposited: " + str(amt))
            print("Deposit successful!")
        else:
            print("Invalid amount!")

    def withdraw(self, amt):
        if 0 < amt <= self.__balance:
            self.__balance -= amt
            self.history.append("Withdrawn: " + str(amt))
            print("Withdrawal successful!")
        else:
            print("Insufficient balance!")

    def transfer(self, other, amt):
        if 0 < amt <= self.__balance:
            self.__balance -= amt
            other.__balance += amt
            self.history.append("Transferred: " + str(amt))
            other.history.append("Received: " + str(amt))
            print("Transfer successful!")
        else:
            print("Transfer failed!")

    def show(self):
        print("Account:", self._acc_no)
        print("Name:", self.name)
        print("Balance:", self.__balance)
        print("History:", self.history)

    @classmethod
    def update_rate(cls, rate):
        cls.interest_rate = rate
        print("Interest rate updated!")

    @staticmethod
    def validate(acc_no):
        return acc_no.isdigit() and len(acc_no) == 10


accounts = {}

while True:
    print("\n--- BANK MENU ---")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Show Account")
    print("6. Update Interest Rate")
    print("7. Total Accounts")
    print("8. Exit")

    ch = input("Enter choice: ")

    if ch == '1':
        no = input("Enter account number: ")
        if BankAccount.validate(no) and no not in accounts:
            name = input("Enter name: ")
            bal = float(input("Enter initial balance: "))
            if bal >= 0:
                accounts[no] = BankAccount(no, name, bal)
                print("Account created!")
            else:
                print("Invalid balance!")
        else:
            print("Invalid account number!")

    elif ch in ['2', '3', '5']:
        no = input("Enter account number: ")
        if no not in accounts:
            print("Account not found!")
        elif ch == '2':
            accounts[no].deposit(float(input("Enter amount: ")))
        elif ch == '3':
            accounts[no].withdraw(float(input("Enter amount: ")))
        else:
            accounts[no].show()

    elif ch == '4':
        a = input("Sender account number: ")
        b = input("Receiver account number: ")
        if a in accounts and b in accounts and a != b:
            amt = float(input("Enter amount: "))
            accounts[a].transfer(accounts[b], amt)
        else:
            print("Invalid accounts!")

    elif ch == '6':
        r = float(input("Enter interest rate: "))
        if r >= 0:
            BankAccount.update_rate(r)
        else:
            print("Invalid rate!")

    elif ch == '7':
        print("Total accounts:", BankAccount.total_accounts)

    elif ch == '8':
        print("Thank you for using the bank!")
        break

    else:
        print("Invalid choice!")


# Sample Output 1:
# --- BANK MENU ---
# Enter choice: 1
# Enter account number: 1234567890
# Enter name: Aman
# Enter initial balance: 5000
# Account created!
#
# Enter choice: 2
# Enter account number: 1234567890
# Enter amount: 2000
# Deposit successful!
#
# Enter choice: 5
# Enter account number: 1234567890
# Account: 1234567890
# Name: Aman
# Balance: 7000.0
# History: ['Deposited: 2000.0']
#
# Enter choice: 8
# Thank you for using the bank!


# Sample Output 2:
# Enter choice: 1
# Enter account number: 1111111111
# Enter name: Aman
# Enter initial balance: 10000
# Account created!
#
# Enter choice: 1
# Enter account number: 2222222222
# Enter name: Riya
# Enter initial balance: 5000
# Account created!
#
# Enter choice: 4
# Sender account number: 1111111111
# Receiver account number: 2222222222
# Enter amount: 2000
# Transfer successful!
#
# Enter choice: 3
# Enter account number: 1111111111
# Enter amount: 15000
# Insufficient balance!
#
# Enter choice: 5
# Enter account number: 2222222222
# Account: 2222222222
# Name: Riya
# Balance: 7000.0
# History: ['Received: 2000.0']
#
# Enter choice: 7
# Total accounts: 2
#
# Enter choice: 8
# Thank you for using the bank!
