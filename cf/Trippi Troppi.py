

t = int(input())


for _ in range(t):

    words = input().split()


    ans = ''.join( a[0] for a in words)

    print(ans)