from main import ATM

def main():
    atm = ATM("Data\\accounts.txt")
    user_account = atm.login()
    if user_account:
        atm.menu(user_account)

if __name__ == "__main__":
    main()