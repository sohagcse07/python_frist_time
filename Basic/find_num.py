
arr = [ 1 , 2 , 2 ,2, 3 , 3 , 4 , 6 , 8]
arr1 = { 0 , 0 , 0 , 1 , 1 , 1 , 1 , 1}

def isOK ( dx , x ):

    if ( arr[dx] < x ): return 0
    else: return 1

if __name__ == "__main__":

    x = 3

    l , r = 0 , len(arr)

    while l < r :

        mid = (l + r )// 2

        if ( isOK(mid , x ) == 0 ): l = mid + 1
        else : r = mid

    ans = l 
    print(ans)

