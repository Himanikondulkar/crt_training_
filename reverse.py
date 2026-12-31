'''
number , reverse = 5678, 0 
while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit 
    number = number // 10
print("Reversed Number:", reverse)
'''
my_list = [1, 2, 3]

# Get the identity of the list
list_id = id(my_list)

# Print the result
print("Identity of my_list:", list_id)