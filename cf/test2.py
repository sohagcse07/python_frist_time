t = int(input())  
for _ in range(t):

    n = int(input())

    s = input()

    cnt1 = s.count('1')  

    
    ans = (n - cnt1) + cnt1* (n - 1)

    print(ans)
