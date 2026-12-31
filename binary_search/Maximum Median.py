
n = 0 
k = 0 
arr = []

def minimumop ( mid):
    global arr ,n
    totalsum = 0

    for i in range(n//2,n):
        if ( arr[i] < mid ):
            totalsum += mid - arr[i]
    

    return totalsum

def isOK ( mid ):
    global k

    if ( minimumop (mid)<= k ): return 0
    return 1


def main():
    global n , k , arr

    n , k = map(int,input().split())


    arr = list(map(int,input().split()))

    arr.sort()

    l , r = 0 , int(1e9) + 1 + k

    while l<r :

        mid = ( l + r ) // 2

        if ( isOK( mid  ) == 0  ):
            l = mid + 1
        else:
            r = mid
    
    print( l - 1 )


if __name__ == "__main__":
    main()