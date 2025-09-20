# find even number in the lists
list_1=[10,11,12,1,2,3,22,33,44,55,66,77,88,99,100]

even_list=[]
for i in  list_1:
    if i%2==0:
        even_list.append(i)

print("The even list is : ",even_list)   