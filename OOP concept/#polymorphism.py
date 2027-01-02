#polymorphism

class vehicle:

    def start(self):
        print("vehicle starting")

class car(vehicle):

    def start(self):
        print("car starts with a key")

class bike(vehicle):

    def start(self):
        print("bike starts with a button")

c1=car()
c1.start()
b1=bike()
b1.start()