
def isOK ( id , x ):

    sum = ( id * ( id + 1 )//2)

    if sum < x : return 0
    return 1



t = int(input())

while(t):

    n = int(input())

    l , r = 0 , n


    while l<r:

        mid = (l+r)//2

        if ( isOK( mid , n ) == 0 ): l = mid + 1 
        else: r = mid

    ans = ( l * ( l + 1)// 2 )

    if ( ans == n ): print( l )
    else: print("NAI\n")