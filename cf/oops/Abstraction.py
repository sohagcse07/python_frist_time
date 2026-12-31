from abc import ABC

class Car(ABC):

    def __init__ ( self , model , brand , year ):

        self.model = model
        self.brand = brand
        self.year = year
        self.engine_start = True

    def StartEngine(self):

        if not self.engine_start:

            print(F"start tha engine{self.model}'s")
            self.engine_start = True
        else:
            print("engine is alrady runring")
    

car1 = Car("Mustang" , "ford" , 1999)

car1.StartEngine()