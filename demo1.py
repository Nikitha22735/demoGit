from abc import ABC, abstractmethod

class demo1(ABC):
    @abstractmethod
    def click(self):
        pass

    def click2(self):
        print("hello")

    @abstractmethod
    def click3(self):
        pass

# demoObj = demo1()
# demoObj.click2()
