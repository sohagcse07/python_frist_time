
import bisect

n , m = map(int,input().split())

a1 = list(map(int,input().split()))
a2 = list(map(int,input().split()))

a1.sort()


for i in range(m):

    print( bisect.bisect_right(a1,a2[i]))
   
