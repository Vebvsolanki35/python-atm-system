class ATM:

    def __init__(self):
        try:
            file = open("atm_data.txt", "r")
            data = file.read().split(",")

            self.pin = data[0]
            self.balance = int(data[1])

            file.close()

        except:
            self.pin = ""
            self.balance = 0

        self.menu()


    def save_data(self):
        file = open("atm_data.txt", "w")
        file.write(self.pin + "," + str(self.balance))
        file.close()


    def menu(self):

        while True:

            print("\n------ ATM MENU ------")
            print("1. Create PIN")
            print("2. Change PIN")
            print("3. Check Balance")
            print("4. Withdraw Money")
            print("5. Deposit Money")
            print("6. Exit")

            try:
                choice = int(input("Enter choice: "))
            except:
                print("Invalid input")
                continue


            if choice == 1:
                self.create_pin()

            elif choice == 2:
                self.change_pin()

            elif choice == 3:
                self.check_balance()

            elif choice == 4:
                self.withdraw_money()

            elif choice == 5:
                self.deposit_money()

            elif choice == 6:
                print("Thank you for using ATM")
                break

            else:
                print("Invalid option")


    def create_pin(self):

        if self.pin != "":
            print("PIN already created")
            return

        self.pin = input("Create PIN: ")
        self.save_data()

        print("PIN created successfully")


    def change_pin(self):

        old_pin = input("Enter old PIN: ")

        if old_pin == self.pin:

            self.pin = input("Enter new PIN: ")
            self.save_data()

            print("PIN changed successfully")

        else:
            print("Incorrect PIN")


    def check_balance(self):

        user_pin = input("Enter PIN: ")

        if user_pin == self.pin:
            print("Your balance is:", self.balance)

        else:
            print("Incorrect PIN")


    def withdraw_money(self):

        user_pin = input("Enter PIN: ")

        if user_pin == self.pin:

            try:
                amount = int(input("Enter amount: "))

                if amount > self.balance:
                    print("Insufficient balance")

                else:
                    self.balance -= amount
                    self.save_data()

                    print("Withdrawal successful")

            except:
                print("Invalid amount")

        else:
            print("Incorrect PIN")


    def deposit_money(self):

        user_pin = input("Enter PIN: ")

        if user_pin == self.pin:

            try:
                amount = int(input("Enter amount: "))
                self.balance += amount

                self.save_data()

                print("Deposit successful")

            except:
                print("Invalid amount")

        else:
            print("Incorrect PIN")


atm = ATM()