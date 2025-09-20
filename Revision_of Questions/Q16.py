# find greatest value in list

list_1=[1,2,33,44,55,22,20,25,99,87,55,110]
greatest=max(list_1)
print(greatest)


#second method 
list_2=[1,2,33,44,55,22,20,25,99,87,55,110]
maximum=list_2[0]
for i in list_2:
    if i > maximum:
        maximum=i
print(maximum)
