#array
marks=[90,100,88,76,89,87,90]
'''
OE = 76
maths =90
sci = 98
python = 99
java = 88
OS = 77
highest = max(OE,maths,sci,python,java,OS)
print ("maximum marks:",highest)

marks=[90,100,88,76,89,87,90]

total= sum(marks)
size = len(marks)
avg = total/size 
print(avg) 

avg = sum(marks)/len(marks)
print(avg)
print(max(marks))
print(min(marks))

detail = ['angd',True,67,990.25]
print(detail[:2])
#[index:step]
#[index:stop_index:step]
print(detail[1:]) 

#append 
print("Before adding a new no",marks)
marks.append(0)
print("after adding a new no",marks)

#insert
marks.insert(3,45)
print("after inserting a new no",marks)

#extend
print("Before extend a new part",marks)
marks.extend([50,40,30])
print("after extend a new part",marks)
'''
#traversal 

for i in range(len(marks)):
    print(marks[i])


name = "Tony Stark Iron"
print(name.replace("Tony Stark", "Himani"))
print(name.replace("Stark", "Haward"))
print(name.replace(" ", "Himani"))

reg_id ="CSE2026125"
print(reg_id[0])
print(reg_id[-2])
print(reg_id[0:3])
print(reg_id[-7:-3])
print(reg_id[-7:7])

print(reg_id)
print(reg_id.strip())
print(reg_id.replace(" ",""))
print(reg_id.upper())
print(reg_id.title())
