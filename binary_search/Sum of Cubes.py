
import sys

def isOK ( id , y ):
     
     if ( id * id * id < y ): return 0
     else: return 1


def solve():
    
        x = int(input())

        a = 1
        while a*a*a<=x:
             a+1
             
             y = x - a ** 3

             l , r = 1 , 10000

             while(l<r):
                  mid = ( l + r )//2

                  if ( isOK( mid , y ) == 0):
                       l = mid + 1
                  else:
                       r = mid

             if l**3 == y:
                  print("yes")
                  return  
           
        print("no")
        
if __name__ == "__main__":

    t = int(sys.stdin.readline().strip())

    for _ in range(t):
        solve()
    
    
