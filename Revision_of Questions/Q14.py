# Q14. print sum of integers type in list

data = [10, 3.5, 'hello', True, None, [1, 2], 20, 'world', False, 15]
total=0
for i in data:
    if type(i)==int:
        total+=i
print("The sum of all integers are : ",total)