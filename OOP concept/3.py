class Mobile :

    def __init__(self,brand,battery):
        self.brand = brand
        self.battery = battery

    def show_info(self):
        print(self.brand , self.battery,"%")

    def charge(self):
        print("battery charged....")
        self.battery = 100
        self.show_info()

    def use_phone(self):
        while True:
            if self.battery >= 20:
                self.battery -= 20
                print("phone used 20%")

            else :
                print("low Battery... please charge")
                break
        

m1 = Mobile("Samsung", 45)
m1.show_info()
m1.charge()
m1.use_phone()
m1.show_info()