class Student:

    def __init__ ( self , name , age , marks ):

        self.age = age 
        self.mark = marks
        self.name = name

    def calculat_grad(self):
        
        if ( self.mark <= 100 and self.mark >=80 ):
            return "A+"
        elif ( self.mark <=79 and self.mark >=70 ):
            return "A"
        elif(self.mark <= 69 and self.mark >= 60):
            return "A-"
        elif(self.mark <= 59 and self.mark >= 50 ):
            return "B"
        elif 40 <= self.mark <= 49 :
            return "C"
        elif 33 <= self.mark <= 39:
            return"D"
        else:
            return"F"

    def details_student(self):

        print(f"Name: {self.name}, Age: {self.age}, Marks: {self.mark}, Grade: {self.calculat_grad()}")
    

class HighSchoolStudent(Student):

    def __init__(self, name, age, marks , school_name ):
        super().__init__(name, age, marks)

        self.school_name = school_name

    def details_student(self):
        super().details_student()
        print(f"School: {self.school_name}")

class CollegeStudent(Student):

    def __init__(self, name, age, marks , college_name ):
        super().__init__(name, age, marks)

        self.colleage_name = college_name
    
    def details_student(self):
        super().details_student()
        print(f"College: {self.colleage_name}")

cl = CollegeStudent("sohag" , 22 , 66 , "BBPI")
cl.details_student()

hs = HighSchoolStudent("Rahim" , 18 , 88 , "Comilla High School")
hs.details_student()




