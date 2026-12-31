
t = int(input())

for _ in range(t):

    n , k = map(int,input().split())

    cnt = 0

    if n % 2 == 0 and k % 2 != 0 :
        k -= 1
    elif n % 2 != 0 and k % 2 != 0:

        n -= k
        k -= 1
        cnt += 1
    
    cnt += ( n + k - 1 ) // k # cull valu 

    print(cnt)