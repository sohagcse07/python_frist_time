# The string representation of an object WITHOUT the __str__() function:
class Person1:

    def __init__(self, name , age):

        self.name = name
        self.age = age
    
p1 = Person1("jhone" , 22 )


print(p1)

# The string representation of an object WITH the __str__() function:
class Person2:

    def __init__ (self , name , age ):

        self.name = name
        self.age = age
    
    def __str__ ( self ):

        s1 = f"{self.name} ({self.age})"
        return s1

p2 = Person2("jhone" , 22 )

print(p2)
        