class ATM():
    def __init__(self,balance=1000):
        self.balance=balance

    def check_balance(self):
        print(f'Your Total Balance is {self.balance}')
        return("-"*10)

    def deposite(self,amount):
        self.balance+=amount
        print(f"Deposited {amount} , Remaining Balance {self.balance}")
        return("-"*10)

    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance-=amount
            print(f"Withdraw amount {amount} , Remaining Balance {self.balance}")
            return("-"*10)
        else:
            print("Insufficient Balance!")
            return("-"*10)

atm=ATM()
while True:

    print("1. Check Balance")
    print("2. Deposite")
    print("3. Withraw")
    print("4. Exit")
    print("-"*10)

    user = input("Enter your Choice: ")

    if user == '1':
        print(atm.check_balance())

    elif user == '2':
        amount = float(input('Enter the Amount to Deposite: '))
        print(atm.deposite(amount))

    elif user == '3':
        amount = float(input('Enter the amount to withraw: '))
        print(atm.withdraw(amount))

    elif user == '4':
        print("Thanks For Using ATM!")
        break
    else:
        print("Invalid choice!!")