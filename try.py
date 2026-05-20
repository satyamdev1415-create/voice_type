class bank:
    def __init__(self,balance):
        self.balance = balance

    def deposite(self, amount):
        self.balance += amount
        print("Deposited : ",amount)

    def withdraw(self,amount):
        self.balance -= amount
        print("Withdraw :",amount)


    def show_balance(self):
        print("Current Balance : ",self.balance)


acc1 = bank(1000)

acc1.deposite(500)
acc1.withdraw(200)
acc1.show_balance() 