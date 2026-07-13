class Circle:
    PI = 3.14

    def __init__(self):
        self.Radious = 0.0
        self.Area = 0.0
        self.Circumference = 0.0

    def Accept(self,R):
        self.Radious = R
        

    def CalculateArea(self):
        self.Area = self.PI * (self.Radious ** 2)

    def CalculateCircumference(self):
        self.Circumference = 2 * self.PI * self.Radious    

    def Display(self):
        print("Radious: ",self.Radious)
        print("Area: ",self.Area)
        print("Circumference: ",self.Circumference)
            
    

obj1 = Circle()
obj2 = Circle()

obj1.Accept(2)
obj1.CalculateArea()
obj1.CalculateCircumference()
obj1.Display()

obj2.Accept(3.14)
obj2.CalculateArea()
obj2.CalculateCircumference()
obj2.Display()




