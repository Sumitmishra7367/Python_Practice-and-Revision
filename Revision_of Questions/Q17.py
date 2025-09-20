# find smallest value in the list

list_1=[1,2,33,44,55,22,20,25,99,87,55,110]
smallest=min(list_1)
print(smallest)

list_2=[1,2,33,44,55,22,20,25,99,87,55,110]
minimum=list_2[0]
for i in list_2:
    if i < minimum:
        minimum=i
print(minimum)