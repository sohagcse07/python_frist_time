
# arr = [2,4,12,17,23,28,34,46,57]
arr = list(map(int,input().split()))

n = len(arr)

l , r = 0,n -1

x = int(input())

ans = -1

while(l<=r):

    mid = ( l + r )//2

    if ( arr[mid] == x  ):
        ans = mid
        break
    elif(arr[mid] < x ):
        l = mid + 1
    else:
        r = mid - 1


if ( ans == -1 ):
    print( "index not found: ")
else:
    print("indx is : " ,ans)