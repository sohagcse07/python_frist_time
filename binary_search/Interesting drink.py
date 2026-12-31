
import bisect

n = int(input())

arr = list(map(int,input().split()))



arr.sort()

q = int(input())


for _ in range(q):

    x = int(input())

    ans = bisect.bisect_right(arr,x)

    print(ans)
