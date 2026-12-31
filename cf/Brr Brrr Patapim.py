

t = int(input())


for _ in range(t):

    n = int(input())

    p = [ 0 ] * ( 2 * n)

    for i in range(n):
        a = list(map(int , input().split()))
        for j in range(n):

            p [ i + j + 1 ] = a[j]
    

    total = ( 2 * n) * ( 2 * n + 1 ) // 2 

    p[0] = total - sum(p[1:2*n])


    print(' '.join(map(str,p)))