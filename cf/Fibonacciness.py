
def max_fibo ( a1 , a2 , a4 , a5 ):

    pasibal_a3 = [a1 + a2 , a4 - a2 , a5 - a4]

    mx_cnt = 0
    for a3 in pasibal_a3:

        cnt = 0

        if a3 == a1 + a2:
            cnt +=1
        if a4 == a2 + a3:
            cnt+=1
        if a5 == a3 + a4:
            cnt +=1
        
        mx_cnt = max( mx_cnt , cnt )

    return mx_cnt
        

t = int(input())

for _ in range(t):

    a1 , a2 , a4 , a5 = map(int,input().split())

    print(max_fibo(a1,a2,a4,a5))

