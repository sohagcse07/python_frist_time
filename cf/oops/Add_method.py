
class cl:

    def __init__ ( self , val ):

        self.val = val
    
    def __add__ ( self , val2 ):

        return cl(self.val + val2.val )

obj1 = cl("soh")
obj2 = cl("ag")
obj3 = obj1 + obj2

print(obj3.val)

class myclass:
    def __init__(self, val):
        self.val = val

    def __add__(self, other):  # Overloading the `+` operator
        return myclass(self.val + other.val)  # Returns a new object

obj1 = myclass(10)
obj2 = myclass(20)
obj3 = obj1 + obj2  # Calls obj1.__add__(obj2)

print(obj3.val)  # Output: 30
