class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposited:", amount)

    def get_balance(self):
        print("Your balance is:", self.__balance)


account = BankAccount(50000)

account.deposit(10000)

account.get_balance()