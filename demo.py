
class firstClass:

    #public
    #protected
    #private
    
    s = "second print statement"    #class variable

    def __init__(self):
        self._s1 = "second print statement"     #instant variable

    def function1(self, a):
        print("Hello my function got triggered from:",a)


    def function2(self, a):
        print("Hello my Second function got triggered from:",a)
        print(s)

    def function3(self, a):
        print("Hello my Third function got triggered from:",a)
        print(s)




# function1("demo file")