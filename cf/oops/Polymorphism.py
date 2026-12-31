
class Car:

    def __init__(self , brand , model):
        
        self.model = model
        self.brand = brand

    def Move(self):

        print("Drive!")

class Boat:

    def __init__ ( self , brand , model ):
        self.model = model
        self.brand = brand
    
    def Move( self ):

        print("Sail!")

class Plane:

    def __init__ (self , brand , model ):

        self.model = model
        self.brand = brand
    def Move(self):
        print("Fly!")


car1 = Car("Ford", "Mustang")
boat1 = Boat("Ibiza", "Touring 20")
plane1 = Plane("Boeing", "747")

for x in ( car1 , boat1 , plane1 ):
    x.Move()