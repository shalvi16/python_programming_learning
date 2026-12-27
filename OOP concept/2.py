class accounts :

    def __init__(self,bal,acc):
        self.balance = bal
        self.account_no = acc

    def debit(self):

        if self.balance <= 0:
            print("Account balance is 0 , cannot debit")
            return
        
        while True:
            try:
                amount = float(input("enter your amount:\n"))
                if amount > 0 and amount <= self.balance:
                    self.balance -= amount
                    print("Rs.", amount,"is debited from your account", self.account_no)
                    break
                elif amount <= 0:
                    print("please enter a valid amount")
                else:
                    print("insufficient balance")
            except ValueError:
                print("please enter a valid amount")

    def credit(self):
        while True:
            try:
                amount = float(input("enter your amount:\n"))
                if amount > 0:
                    self.balance += amount
                    print("Rs.", amount , "is Credited to your account No.", self.account_no)
                    break
                else:
                    print("please enter a valid amount")
            except ValueError:
                print("please enter a valid amount")

    def check_bal(self):
        print("Available Balance = ", round(self.balance,2))

while True:
    raw_bal = input("Enter your Balance:\n").strip()
    if raw_bal == "":
        print("please enter amount")
        continue

    try:
        bal = float(raw_bal)
        if bal < 0:
            print("Enter a Positive balance amount")
        else:
            break
    except ValueError:
        print("invalid input ,try numbers....")

while True:
    raw_acc_no = input("Enter your 14 or more digit account number:\n").strip()
    if raw_acc_no == "":
        print("You have entered nothing ,please enter a valid account number")
        continue

    if not raw_acc_no.isdigit():
        print("invalid input , please enter digits only")
    elif len(raw_acc_no) < 14:
        print("Enter 14 or more digit account number")
    else:
        acc = raw_acc_no
        break

acc1 = accounts(bal,acc)
acc1.debit()
acc1.credit()
acc1.check_bal()
