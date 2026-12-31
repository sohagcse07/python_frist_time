

def isOK( a , b , c , k , x ):

    val = a*x*x + b * x + c
    return val >= k

t = int(input())


for _ in range(t):

    a , b , c , k = map(int,input().split())

    l , r = 0 , int(1e9)

    while l<r :

        mid = (l+r)//2

        if ( isOK( a , b, c , k , mid ) == 0 ): 
            l = mid + 1
        else:
            r = mid

    print(l)

    

