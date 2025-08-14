class ATM:
    def __init__(self,Balance,name,Account_number):
        self.balance=Balance
        self.pin='1325'
        self.name=name
        self.Account_number=Account_number
        
    def Authentication(self):
        enter_pin=(input('enter 4 digit pin: '))
        if enter_pin==self.pin:
           print(' Athentication successfully done.\n')
           return True
        else:
            print('Incorrect PIN access denied')
            return False

    def Deposit(self):
        amount=float(input('enter amount'))
        if amount>0:
            self.balance+=amount
            print(f"deposit successfully done {amount:.2f}")
        else:
            print("insufficient balance")
             
    def Withdraw(self):
        amount=float (input('enter the withdraw amount: '))
        if amount<=self.balance:
            self.balance-=amount
            print(f"Amount withdraw successfully done {amount:.2f}")
        else:
            print("Insufficient Balance")

    def Check_balance(self):
        print(f"current amount is {self.balance:.2f}")

    def Option_menu(self):
        while True:
            print('\n1.Current baCheck balance')
            print('2.Deposit')
            print('3.Withdraw ')
            print('4.Exit/cancel')
            choose=int(input('enter to choose options : '))
            if choose==1:
                self.Check_balance()
            elif choose==2:
                self.Deposit()
            elif choose==3:
                self.Withdraw()
            elif choose==4:
                print("Thankyou for using the ATM ")
                break
            else:
             print("Invalid option: Please Try again.")
             
atm=ATM(500000,'Vishnu','12345678')
for Attempt in range(3):
    if atm.Authentication():
          atm.Account_number
          atm.Option_menu()
          break
    else:
     print("Attempt left: {2-Attempt}")
else:
 print("Too many failed attempts. Card blocked.")