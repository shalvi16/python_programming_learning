class student :
    def __init__(self,name,marks):
        self.name = name 
        self.marks = marks

    def avg_marks(self):
        avg = round(sum([m for m in self.marks])/3,2)

        print("Hi" , self.name ,"your average marks is" , avg) 

s1 = student("tony",[92,26,76])
s1.avg_marks()
 