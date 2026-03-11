# ATM Machine Project - OOP + File I/O + Exception Handling
# Author: Md Mazhar

class Account:
    def __init__(self, account_no, name, pin, balance):
        self.account_no = account_no
        self.name = name
        self.pin = pin
        self.balance = balance

    def check_balance(self):
        print(f"Current balance: {self.balance:.2f}")

    def deposite(self, amount):
        if amount <= 0:
            print("Deposite amount must be positive.")
            return
        self.balance += amount
        print(f"{amount:.2f} deposite successfully.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Withdrawal amount must be positive.")

        if amount >= self.balance:
            print("Insufficient balance.")
            return
        self.balance -= amount
        print(f"{amount:.2f} withdrawn successfully.")
