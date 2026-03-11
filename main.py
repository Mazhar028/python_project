'''main functionality of the program or brain of the program'''
import os
from account import Account


class ATM:
    def __init__(self, data_file):
        self.data_file = data_file
        self.accounts = {}
        self.load_accounts()

    def load_accounts(self):
        """loads all the users data"""
        if not os.path.exists(self.data_file):
            with open(self.data_file, 'w') as f:
                f.write("1001,Nahida,1234,5000\n")
                f.write("1002,Aarfa,4567,3000\n")

        with open(self.data_file, 'r') as f:
            for line in f:
                account_no, name, pin, balance = line.strip().split(",")
                self.accounts[account_no] = Account(account_no, name, pin, balance)

    def upgrade_accounts(self):
        """upgrades the user data after deposite or withdrawal"""
        with open(self.data_file, "w") as f:
            for acc in self.accounts.values():
                f.write(f"{acc.account_no}, {acc.name}, {acc.pin}, {acc.balance}\n")

    def login(self):
        acc_no = input("Enter Account Number: ").strip()
        pin = input("Enter PIN: ").strip()

        if acc_no in self.accounts and self.accounts[acc_no].pin == pin:
            print(f"\nWelcome, {self.accounts[acc_no].name}!\n")
            return self.accounts[acc_no]
        else:
            print("Invalid credential.\n")
            return None
        
    def menu(self, account):
        while True:
            print("\n===== ATM Menu =====")
            print("1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")
            
            try:
                choice = int(input("Enter your choice (1-4): ").strip())
            except ValueError:
                print("Invalid input! Please enter a numeric value.")
                continue

            try:
                if choice == "1":
                    account.check_balance()
                elif choice == "2":
                    amount = float(input("Enter amount to deposite: ₹"))
                    account.deposite(amount)
                    self.upgrade_accounts()
                elif choice == "3":
                    amount = float(input("Enter amount to withdraw: ₹"))
                    account.withdraw(amount)
                    self.upgrade_accounts()
                elif choice == "4":
                    print(f"Thank you for using Python ATM, {account.name}! Goodbye!\n")
                    break
                else:
                    print("Invalid choice. Please enter a numeric value.")
            except ValueError:
                print("Invalid input! Please enter a numeric value.")
            except Exception as e:
                print("Unexpected error:", e)


    




    
        