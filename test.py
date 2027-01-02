import sys

def solve():
    data =list(map(int,sys.stdin.read().split()))
    n = data[0]

    tray = data[1:n+1]
    index = 0 

    for i in range(n):
     if tray[index]!=0:
         tray[index]= tray[i]
         index+=1
        
     while index <n :
         tray[index]=0
         index+=1


    print(*tray)
         

if __name__ == "__main__" :
     solve() 

     