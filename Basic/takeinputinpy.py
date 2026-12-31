
#basic input (string)

name = input("Enter your name: ")
print ( "hello," +name+ "!")

#inter input 

a = int(input("enter a num: "))

print ("your num: ", a )

# float input
num = float(input("Enter a decimal number: "))
print("You entered:", num)

#Multiple Inputs (Space-separated)

a , b = map(int,input("enter your tow num: ").split())

print ( "sum" , a + b )

#List Input
numbers = list(map(int, input("Enter numbers: ").split()))
print("Numbers list:", numbers)
