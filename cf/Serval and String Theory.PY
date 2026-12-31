
def solve():

    t = int(input())
   
    

    for _ in range(t):

        n , k = map(int,input().split())

        ss = input().strip()

        f1 = False

        for i in range(len(ss) - 1):

            if ( ss[i] != ss[i+1]):
                f1 = True
                break
        
        if k>= 1:

            if f1:
                print("Yes\n")
            else:
                print("NO\n")
            continue
    
        if f1 == False:
            print("NO\n")
            continue
        
        ss1 = ss[::-1]

        if ( ss < ss1 ):

            print("Yes\n")
        else:
            print("No\n")

solve()