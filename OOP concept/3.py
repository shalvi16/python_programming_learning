class student :
    def __init__(self):
        self.roll = None
        self.name = None 
        self.marks =[]

    def get_roll(self):
        while True:
            roll = input("Enter Roll No.:\n").strip()
            if roll.isdecimal():
                self.roll = str(int(roll))
                return self.roll
            print("Enter Roll No. in digits")
            continue

    def get_name(self):
        while True:
            name = input("Enter Name:\n").strip().title()
            clean_name = name.replace(" ","")
            if len(clean_name) > 2 and  clean_name.isalpha():
                self.name = name 
                return self.name
            print("Please enter a valid name\n")

   
    def get_marks(self):
        while True:
            try:
                sub = int(input("enter the number of subject:\n"))
                if 1 <= sub and sub <=5 :
                    break
                else:
                    print("enter valid number of subject:")
            except ValueError:
                print(("enter valid number:"))

        raw_marks = []
        for i in range(sub):
            while True:
                try:
                    marks = float(input(f"Enter marks for subject {i + 1} (0-100):\n").strip())
                    if 0 <= marks <= 100:
                        raw_marks.append(marks)
                        break
                    else:
                        print("Marks 0 se 100 ke beech hi daalo!")
                except ValueError:
                    print("Enter a valid number!")

        self.marks = raw_marks
        return self.marks

    def view

s1 = student()
s1.get_roll()
s1.get_name()
s1.get_marks()


print(s1.roll)
print(s1.name)
print(s1.marks)

