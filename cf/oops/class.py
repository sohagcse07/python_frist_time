class myclass:

    x = 45
    def __init__ (me):

        name = "sohag"
        me.roll = 677690
        me.name = "sohag"
        me.marks = 3.45

p1 = myclass()

print(p1.name , p1.marks , p1.x)


class person:
    def __init__(self , name , age ):

        self.name = name
        self.age = age

p2 = person("jhon" , 23)

print(p2.name , p2.age)

class student:

    def __init__ (self , name , roll , age , marks ):

        self.name = name
        self.roll = roll
        self.age = age
        self.mark = marks
        
    def study(self):
        print("Iam "  + self.name +" Studying")

    def play(self):
        print("Now Iam Going Play")

s1 = student("sohag" , 677690 , 22 , 3.45 )

print(s1.name)
print(s1.study(),s1.play())
