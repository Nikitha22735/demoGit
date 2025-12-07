from abstraction import abstractionMethod

class secondClass(abstractionMethod):
    def click(self):
        print("im an abstract")

    def get(self):
        print("im an abstract")
     

obj1 = secondClass()

obj1.click()