

a = [5 , 12 , 23]

dp = [-1] * 1000005

def IsPosibable( n ):

    if ( n < 0 ) : return 0
    if ( n == 0 ): return 1

   

    if (dp[n] != -1): return dp[n]
    
    ans = 0

    for i  in (a):

        if ( IsPosibable( n - i)): 
            ans = 1 
            break
        

    dp[n] = ans

    return ans


if __name__ == "__main__":

    n = int(input())

    print( "yes" if IsPosibable(n) else "no")


   