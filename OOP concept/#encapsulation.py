#encapsulation

class Bankaccount:

    def __init__(self,balance):
        self.__balance = balance

    def show_balance(self):
        print("you account balance is",self.__balance)

    def deposit(self):
        while True:
            amount = input("enter ur amount:\n")
            if amount == "":
                print("enter a valid amount")
            else:
                try:
                    amount = float(amount)
                    if amount <= 0 :
                        print("enter amount in positive value:")
                    else:
                        self.__balance += amount
                        self.show_balance()
                        break        
                except ValueError:
                    print("enter a valid amount:")

    def withdraw(self):
        while True:
            amount = input("enter ur amount:\n")
            if amount == "":
                print("enter a valid amount")
            else:
                try:
                    amount = float(amount)
                    if amount <= 0 :
                        print("enter amount in positive value:")
                    else:
                        if amount <= self.__balance:
                            self.__balance -= amount
                            self.show_balance()
                            break
                        else:
                            print("insufficient balance")        
                except ValueError:
                    print("enter a valid amount:")
    

            
ac1 = Bankaccount(1000)
ac1.show_balance()
ac1.deposit()
ac1.withdraw()

        