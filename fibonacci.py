def fibo(round):
    a , b = 0, 1
    print(a)
    print(b)
    for i in range(round):
        c = a+b 
        a = b
        b = c
        print(c)


fibo(10)


def fibo(n):
    if n <2:
        return n 
    else :
        return fibo (n-1)+ fibo(n-2)


round = 10
for i in range(round):
    print(fibo(i), end=" ")

