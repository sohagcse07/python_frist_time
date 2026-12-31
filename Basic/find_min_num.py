arr = [56 , 50 , 30 , 10 , 5 , 60 , 67 , 1999 , 10000]

def isOK ( id ):

    if ( arr[id] < arr[0] ):
        return 0
    else:
        return 1
    

l , r = 0 , len(arr)

while l < r :

    mid = ( l + r )//2

    if (isOK(mid) == 0 ): l = mid + 1
    else: r = mid

ans = l - 1
print(ans)