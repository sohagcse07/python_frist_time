class Animal:

    def make_sound(self):
        pass


class Dog(Animal):

    def make_sound(self):

        print("Bark")

class Cat(Animal):

    def make_sound ( self ):

        print( "Meow")


dog1 = Dog()
cat1 = Cat()

dog1.make_sound()
cat1.make_sound()