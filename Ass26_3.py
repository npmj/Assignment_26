class Arithmatic:
   
    def __init__(self):
        self.Value1 = 0
        self.Value2 = 0

    def Accept(self,value1,value2):
        self.Value1 = value1
        self.Value2 = value2
        

    def Addition(self):
        return print(self.Value1 + self.Value2)

    def Substarction(self):
        return print(self.Value1 - self.Value2) 

    def Multiplication(self):
        return print(self.Value1 * self.Value2)

    def Division(self):
        return print(self.Value1 / self.Value2)  

obj1 = Arithmatic()
obj2 = Arithmatic()

obj1.Accept(2,2)
obj1.Addition()
obj1.Substarction()
obj1.Multiplication()
obj1.Division()

obj2.Accept(15.3,2)
obj2.Addition()
obj2.Substarction()
obj2.Multiplication()
obj2.Division()




