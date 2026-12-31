
import bisect 

def LowerBound ( arr , x ):

    l , r = 0 , len(arr)


    while( l < r ):

        mid = ( l + r ) // 2

        if ( arr[mid] >= x ):
            r = mid
        else:

            l = mid + 1

    return l

def upperBound ( arr , x ):

    l , r = 0 ,  len(arr)

    while l < r :

        mid = ( l + r )// 2

        if ( arr[mid] > x ):

            r = mid
        else:
            l = mid + 1
            
    return l


arr = list( map( int , input().split()))

x = int(input())

lb = LowerBound(arr , x )
ub = upperBound(arr , x )

print(lb , ub )

arr1 = [2, 4, 12, 12, 12, 17, 23, 28, 34, 46, 57]
x1 = 12

lb1 = bisect.bisect_left(arr1 , x1 )
up1 = bisect.bisect_right( arr1 , x1 )

print ( f"lower indx: {lb1}, upper indx: {up1} ")

