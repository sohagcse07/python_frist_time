from abc import ABC

class Car:

    def __init__(self , brand , model , year ):

        self.brand = brand
        self.model = model
        self.year = year
    
    def printDetails(self):
        pass

    def acceclerate(self):

        print ( "Speed up !")
    
    def brak_applied ( self ):

        print( "Car Stopped")


class Hatchback(Car):

    def printDetails(self):

        print( "Brand: " , self.brand)
        print( "Model: " , self.model)
        print( "Year: " , self.year)

    def SunRof(self):

        print ( "Not Having this Feature")
    

class SUV(Car):

    def printDetails(self):
        print( "Brand: " , self.brand)
        print( "Model: " , self.model)
        print( "Year: " , self.year)

    def SunRof(self):

        print( "Available")


car1 = Hatchback("Maruti", "Alto", "2022")

car1.printDetails()
car1.acceclerate()
car1.SunRof()
    
        