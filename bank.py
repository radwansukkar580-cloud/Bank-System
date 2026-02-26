from datetime import datetime

class BankAccount:

    def __init__(self, data):
        self.data = data
        self.__balance = data["balance"]

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be positive")
            return

        self.__balance += amount
        self.data["balance"] = self.__balance

        self.data["transactions"].append({
            "type": "deposit",
            "amount": amount,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

        print(f"{amount} added successfully")

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be positive")
            return

        if amount > self.__balance:
            print("Insufficient balance")
            return

        self.__balance -= amount
        self.data["balance"] = self.__balance

        self.data["transactions"].append({
            "type": "withdraw",
            "amount": amount,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

        print(f"{amount} withdrawn successfully")

    def show_balance(self):
        print(f"Your balance is: {self.get_balance()}")

    def show_transactions(self):
        if not self.data["transactions"]:
           print("No transactions yet.")
           return
        
        for t in self.data["transactions"]:
            print(f"{t['time']} | {t['type'].capitalize()} | {t['amount']}")
    
    def get_balance(self):
        return self.__balance
    
class SavingsAccount(BankAccount):

    def withdraw(self, amount):
        if amount > 1000:
            print("Cannot withdraw more than 1000 in one transaction")
            return
        super().withdraw(amount)