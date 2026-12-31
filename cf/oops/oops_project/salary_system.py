from abc import ABC , abstractclassmethod

class Employee(ABC):

    def __init__(self , emp_name , emp_id ):

        self.employe_name = emp_name
        self.employe_id = emp_id

    
    def calculat_salary(self):
        pass

    def display(self):
        pass


class fulltime(Employee):

    def __init__(self, emp_name, emp_id , montly_salary ):
        super().__init__(emp_name, emp_id)

        self.monty_salary = montly_salary

    
    def calculat_salary(self):
        return self.monty_salary
    
    def display(self):

        print( f"Full_time employ :{self.employe_name} , id :{self.employe_id} , selary : {self.monty_salary}")
    

class PartTime(Employee):

    def __init__(self, emp_name, emp_id , work_hour ,  hour_rat ):
        super().__init__(emp_name, emp_id)

        self.work_time = work_hour
        self.hour_rat = hour_rat

    
    def calculat_salary(self):

        return ( self.work_time * self.hour_rat)

    def display(self):

        print(f"Part_time employ: {self.employe_name} , id:{self.employe_id} hour salary:{self.hour_rat}, hour worked:{self.work_time} selary:{self.calculat_salary()}")
    

emp1 = fulltime("Sohag", 101, 50000)
emp2 = PartTime("Rahim", 102, 20, 120)

employee = [emp1,emp2]

for emp in employee:

    emp.display()
