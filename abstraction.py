from abc import ABC, abstractmethod

class abstractionMethod(ABC):

    @abstractmethod
    def click(self):
        pass

    @abstractmethod
    def get(self):
        pass

    def abc_function2(self):
        print("printing nonabstract function")
