'''
def groot(name):    
    print("Hello", name)

#for i in range(5):
groot("Alice") 


def sum (a, b):
    return a + b

result = sum(3, 5)
print(result)


def add():
    a = 10
    b = 20
    return a + b

result = add()

print(result)


a = int(input("Enter your no:"))
b = int(input("Enter your no:"))
c = int(input("Enter your no:"))

def largest(a, b, c):
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    else:
        return c

result = largest(a, b, c)
print("The largest number is:", result)


def goolu(num):
    total = 0
    while num > 0:
        total += num % 10
        num //= 10
    return total
print("Sum of digits:", goolu(123450))



def factorial(n):
    if n == 1:
        return 1
    else:
        return n * factorial(n - 1)

result = factorial(5)
print("The factorial of 5 is:", result)


def doom(num):
    fact = 1
    while num > 0:
        fact= num * fact
        num =num - 1
    return fact

result = doom(5)
print("The factorial of 5 is:", result)


def doom(num):
    fact = 1
    for i in range(1, num + 1):
        fact = i * fact
    return fact


result = doom(5)
print("The factorial of 5 is:", result)

def victor(num):
    if num==1  or num==0:
        return 1
    return num * victor(num-1) 

print(victor(0))
'''



def count_vowels(text):
    count = 0 
    for character in text.lower():
        if character in "aeiou":
            count += 1
        return count

result = count_vowels("Himani")
print("number of vowels:", result)


