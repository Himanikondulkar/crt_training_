#reverse triangle
def solve(line):

    for i in range(line,0,-1):
        print("*" *i)
solve(8)  

#right angle triangle
def solve(line):

    for i in range(line):
        print("*" *i)
solve(8)  

#one line
def tri(line):
    for i in range(line):
        for j in range(line):
            print("*", end=" ")
tri(8)            

#Square
def tri(line):
    for i in range(line):
        for j in range(line):
            print("*", end=" ")
        print(end = "\n")    
tri(8)            

#with spaces
def tri(line):
    for i in range(line):
        for j in range(i):
            print("*", end=" ")
        print(end = "\n")    
tri(8)            



#right angle triangle
def solve(line):

    for i in range(line):
        print("*" *i)
         
solve(8)  
#reverse triangle
def solve(line):

    for i in range(line,0,-1):
        print("*" *i)     
solve(8)



def tri(line):
    for i in range(line):
        for j in range(line-i):
            print("", end=" ")

        for k in range(i):
            print("*" , end=" ")    
        print(end = "\n")    
tri(8) 



def tri(line):
    for i in range(line):
        for j in range(line-i):
            print("", end=" ")

        for k in range(i):
            print(k+1 , end=" ")    
        print(end = "\n")    
tri(8) 


def tri(line):
    for i in range(line):
        for j in range(line-i):
            print(" ", end=" ")

        for k in range(i):
            print(k+1 , end=" ")    
        print(end = "\n")    
tri(8) 


def tri(line):
    for i in range(line):
        for j in range(line-i):
            print(j+1, end=" ")

        for k in range(i):
            print(" " , end=" ")    
        print(end = "\n")    
tri(8)




nums = [4,1,7,2]
nums.sort(reverse=True)
print(nums)


def star(line):
    for i in range(line):
        for j in range(line):
            if i == 0 or i == line-1 or j == 0 or j == line-1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()

star(10)




x=5
def change(): 
    x += 2
change()

print(x)


