from bank import BankAccount
from bank import SavingsAccount
from datetime import datetime
import os
import json

name = input("Enter your name: ")

if os.path.exists(f"{name}.json"):
    with open(f"{name}.json", "r") as f:
        data = json.load(f)
else:
    data = {
        "name": name,
        "balance": 0,
        "transactions": []
    }

account = SavingsAccount(data)

while True:
    try:
        number = int(input(
            "\n1- Deposit\n"
            "2- Withdraw\n"
            "3- Show Balance\n"
            "4- Show Transactions\n"
            "5- Exit\n"
        ))
    except ValueError:
        print("Invalid choice")
        continue

    if number == 1:
        try:
            amount = float(input("Enter amount: "))
            account.deposit(amount)
        except ValueError:
            print("Invalid amount")

    elif number == 2:
        try:
            amount = float(input("Enter amount: "))
            account.withdraw(amount)
        except ValueError:
            print("Invalid amount")

    elif number == 3:
        account.show_balance()

    elif number == 4:
        account.show_transactions()

    elif number == 5:
        print("Goodbye 👋")
        break

    else:
        print("Invalid choice")

    with open(f"{name}.json", "w") as f:
        json.dump(data, f, indent=4)