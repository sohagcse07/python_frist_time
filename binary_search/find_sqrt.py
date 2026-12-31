
# 35
# 36
# 37
# 27
# 0 , 1 , 4 , 9 , 16 , 25 , 36 , 59
# 35
# 0 , 1 , 2 , 3 , 4 , 5 , 6  ... // 6 * 6 = 36 , 4 * 4 = 16 if  4 * 4 <= n so ret
# 0  0    0   0   0   0   1 .....


def isOK (  id ,  x ):

    return ( id * id >= x )

n = int(input())

l , r = 0 , n

while ( l < r ):

    mid = ( l + r ) // 2

    if ( isOK( mid , n ) == 0 ): l = mid + 1
    else: r = mid

ans = (l - 1) * (l - 1)
print( ans )
