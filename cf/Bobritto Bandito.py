
t = int(input())


for _ in range(t):

    n , m , l , r  = map( int , input().split())

    d = ( n - m )
    if ( abs(l) >= d ):

        print( l + d , ' ' , r )
    else:

        print( 0 , ' ' , r - l - d )