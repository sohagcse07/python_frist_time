

def isOk ( mid , k , n):

    pos = mid - mid // n

    if ( pos < k ):
        return 0
    return 1

t = int(input())

for _ in range(t):

    n , k = map(int,input().split())

    l , r = 1 , 2 *k + 1

    while l<r :

        mid = (l+r)//2

        if ( isOk( mid , k , n ) == 0 ):
            l = mid + 1
        else:
            r = mid
    
    print(l)