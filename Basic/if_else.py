import random

"""
x = int(input())

if ( x > 10 ):
    print("number is greter then 10:")
elif( x == 10):
    print ("number is equal 10:")
else:
    print( "number is less then 10:")

"""
r = random.randint(1 , 20 )


while(1):

    x = int(input())

    if (x<r ):
        print( "try smal num ")
    elif(x>r):
        print ( "try greter num ")
    else:
        print ( " the number is: ")
        break;