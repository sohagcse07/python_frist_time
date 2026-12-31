

def insertIn( arr , x , y ):

    arr.insert(x,y)

n = int(input())

arr = []

for i in range(n):

    inp = input()

    if ( inp.find("insert") >= 0 ):

        a = inp[7:]

        x,y = a.split()

        x = int(x)
        y = int(y)
        insertIn(arr , x , y )

    elif(inp.find("remove") >= 0 ):
        a = inp[7:]

        a = int(a)
        arr.remove(a)
    elif(inp.find("append") >= 0 ):

        a = inp[7:]

        a = int(a)
        arr.append(a)
    elif(inp.find("sort") >= 0 ):
        arr.sort()
    elif(inp.find("print")>= 0 ):

        print(arr)
    elif( inp.find("pop") >= 0 ):
        arr.pop()
    else:
        arr.reverse()
