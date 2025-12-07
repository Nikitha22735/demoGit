from demo1 import demo1

class Car(demo1):
    pass
    def click(self):
        print("Car started")

car = Car()
car.click()  # must override abstract method
# car.click3()   # inherited normal method
