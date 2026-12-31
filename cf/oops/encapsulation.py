#publice class ami eta anywhare access korte parbo like inside class or outside class
class Public:

    def __init__ ( self , name , age ):

        self.name = name # public attibut
        self.age = age
    
    def disply(self ):

        print(self.name , "" , self.age ) #public method

obj = Public("sohag" , 22) 
obj.disply() # accesable

print(obj.name) # accessable

class Protected:

    def __init__ ( self , name , age ):

        self._name = name # Protected attribute
        self._age = age #  single  underscore (_) diya protected class difine kora hoy 


class Subclass(Protected):

    def  display( self ):

        print( self._name , "" , self._age )  # Accessible in subclass

obj1 = Subclass("sabiya" , 19)
obj1.display()


class Private:

    def __init__(self):

        self.__name = "hira" # Private attribute
        self.__age = 17 # dubable underscore(__) diya private difine kore hoy 

    
    def display ( self ):

        return self.__name , self.__age # Access through public method
    

obj2 = Private()
print( obj2.display())
# print(obj2.__name) # Raises AttributeError


