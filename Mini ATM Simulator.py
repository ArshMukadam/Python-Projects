class ATM:
    def __init__(self,account_number,pin,balance=0.0):
        self.account_number=account_number
        self.pin=pin
        self.balance=balance
        self.transaction_history=[]
    def deposit(self,amount):
        if amount > 0:
            self.balance+=amount
            self.transaction_history.append(f"Deposited : {amount:.2f}")
            return True
        return False
    
    def Withdraw(self,amount):
        if 0 < amount <= self.balance:
            self.balance-=amount
            self.transaction_history.append(f"Withdrawn : {amount:.2f}")
            return True
        return False
    def check_balance(self):
        return self.balance
    def get_history(self):
        return self.transaction_history
print("\n********Welcome To The ATM********")
pin=int(input("\nEnter the pin:"))
if pin==1234:
    player1=ATM("1234567890",1234,1500.00)
    while True:
        a=int(input("\nEnter the operation : 1.Deposit 2.Withdraw 3.Check Balance 4.Transaction History 5.Exit : "))
        if a==1:
            dep=int(input("\nEnter the amount you want to deposit: "))
            player1.deposit(dep)
            print("\n\nYour amount has been Deposited:",dep)

        elif a==2:
            cre=int(input("\nEnter the amount you want to Withdraw: "))
            player1.Withdraw(cre)
            print("\nYour amount has been Withdrewn:",cre)
        elif a ==3:
            print("\nCurrent balance",player1.check_balance())
        elif a ==4:
            print("\nTransaction history\n",player1.get_history())
        elif a==5:
            print("\nThank You for Visiting Our ATM")
            break
        else:
            print("Invalid choice, Please enter the correct number!")
else:
    print("Invalid Pin")