num1 = int(input("Enter your no:"))
num2 = int(input("Enter your no:"))
if num1 > num2:
    print(f"{num1} is greater")
elif num2 > num1:
    print(f"{num2} is greater")

print ("Greater no is:", max(num1,num2))