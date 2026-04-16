class BankAccount:
    def __init__(self):
        print("Account is created..")
        self.name=input("enter your name: ")
        self.balance=0

    def greet(fx): #decorater function
        def wrapper(self, **args):
            print("function is called succesfuly.")
            result=fx(self, **args)
            print("function is finished")
            return result

        return wrapper
    
    @greet #decorater applied to the deposit function
    def deposit(self):
        D_amount=int(input("Enter amount to deposit:"))
        self.balance=self.balance + D_amount
        return self.balance
    
    @greet #decorater applied to the withdraw function
    def withdraw(self):
        W_amount=int(input("Enter amount to withdraw:"))
        if self.balance>=W_amount:
            self.balance=self.balance - W_amount
            return self.balance
        else:
            print("your balance is not sufficent to withdraw the amount: ")
           


acc1=BankAccount()

while True:
    ch=int(input("1.Deposit\n2.Withdraw\n3.Exit\nEnter your choice (1,2 or 3): "))
    if ch==1:
     avai_balanc=acc1.deposit()
     print("your available balance is: ",avai_balanc)
    elif ch==2:
        avai_balanc=acc1.withdraw()
        print("your available balance is: ",avai_balanc)
    elif ch==3:
        exit()
    else:
        print("Wrong choice!! try againg...")



