class ATM:
    def __init__(self):
        self.balance=0
        self.pin=""
        self.menu()
    
    def menu(self):
        print("hello welcome to the atm")
        print("1.create pin")
        print("2.change pin")
        print("3.check balance")
        print("4.withdraw money")
        print("5.deposit money")
        print("6.exit")


        choice=int(input("enter your choice: "))

        if choice==1:
            self.create_pin()
        elif choice==2:
            self.change_pin()
        elif choice==3:
            self.check_balance()
        elif choice==4:
            self.withdraw_money()
        elif choice==5:
            self.deposit_money()
        else:
            self.exit()

    def create_pin(self):
        user_pin=input("Create your pin: ")
        self.pin=user_pin

        print("Pin successfully created ")
        self.menu()

    def change_pin(self):
        old_pin=input("Enter your pin: ")
        if old_pin==self.pin:
            new_pin=input("Enter your new pin: ")
            self.pin=new_pin
            print("Pin successfully changed ")
        else:
            print("Invalid pin")
        self.menu()

    def check_balance(self):
        user_pin=input("Enter your pin: ")
        if user_pin==self.pin:
            print("Your balance is",self.balance)
        else:
            print("Invalid pin")
        self.menu()

    def withdraw_money(self):
        user_pin=input("Enter your pin: ")
        if user_pin==self.pin:
            amount=int(input("Enter the amount to withdraw: "))
            if amount>self.balance:
                print("Insufficient balance")
            else:
                self.balance=self.balance-amount
                print("Amount successfully withdrawn ")
        else:
            print("Invalid pin")
        self.menu()

    def deposit_money(self):
        user_pin=input("Enter your pin: ")
        if user_pin==self.pin:
            amount=int(input("Enter the amount to deposit:"))
            self.balance=self.balance+amount
            print("Amount successfully deposited ")
        else:
            print("Invalid pin")
        self.menu()

            

atm = ATM()
        