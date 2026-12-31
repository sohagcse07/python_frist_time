
import sys


mx = 200000 + 5

n , k , q = map(int,input().split())

cnt = [0] * mx

for i in range(n):
    l , r = map(int,input().split())

    cnt[l] +=1
    cnt[r+1] -=1

PreSum = [0] * mx

for i in range(1,mx):

    PreSum[i] = PreSum[i-1] + cnt[i]

valid = [0]*mx

for i in range(1,mx):
    if ( PreSum[i] >= k ):
        valid[i]= 1
    else:
        valid[i] = 0


valid_PreSum = [0] * mx

for i in range( 1 , mx ):

    valid_PreSum[i]= valid_PreSum[i-1] + valid[i]

while(q):
    a , b = map(int,input().split())

    print( valid_PreSum[b] - valid_PreSum[a-1],'\n' )

