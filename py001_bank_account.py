class BankAccount :
    def __init__(self,account_holder,account_number,balance):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance

    def deposite(self,amount):
        self.balance += amount
        print(amount,"Succesfully Deposited !!")
        print("your current balance is", self.balance)

    def withdraw(self,amount):
        if amount < 0:
             print("Invalid Input !!!")
        elif amount <= self.balance:
             self.balance -= amount
             print(amount,"Succesfully Withdraw !!")
             print("Your current Balance is", self.balance)

        else:
            print("Insufficient Balance")
            
    def display_balance(self):
         print(self.balance,"is your current balance")

    def display_account_details(self):
         print("Account Holder :",self.account_holder)
         print("Account Number :",self.account_number)
         print("Initial Balance :",self.balance)

Ac1 = BankAccount("Avishkar",23234,5000)

Ac2 = BankAccount("Om",21463724,200000)

Ac1.display_account_details()
Ac1.deposite(2000)
Ac1.withdraw(1500)
Ac1.withdraw(10000)
Ac1.deposite(-2000)
Ac1.display_balance()
