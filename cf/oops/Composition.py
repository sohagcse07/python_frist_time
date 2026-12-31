
class component:

    def __init__(self):

        print('Component class object created...')
    
    def m1(self):
        print('Component class m1() method executed...')


class  Composite:

    def __init__(self):
        
        self.obj = component()

    def m2 (self):

        print('Composite class m2() method executed...') 

        self.obj.m1


obje2 = Composite() 

obje2.m2()