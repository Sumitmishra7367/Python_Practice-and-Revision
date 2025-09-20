# Q6 (sorting)

# Ascending Order vise

unsorted_list = [34, 12, 56, 78, 1, 99, 23]
sorted_list=[]
while unsorted_list:

    minimum=unsorted_list[0]
    for i in unsorted_list:
        if i < minimum:
            minimum=i
    sorted_list.append(minimum)
    unsorted_list.remove(minimum)

print(sorted_list)

# Descending Order


unsorted_list = [34, 12, 56, 78, 1, 99, 23]
sorted_list=[]
while unsorted_list:
    maximum=unsorted_list[0]
    for i in unsorted_list:
        if i >maximum:
            maximum=i
    sorted_list.append(maximum)
    unsorted_list.remove(maximum)
print(sorted_list)
        
