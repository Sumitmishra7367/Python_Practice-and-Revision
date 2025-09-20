# Q5 (even/odd separation ke liye)

mixed_numbers = [10, 15, 22, 33, 42, 55, 60, 71, 82, 95]
even_list=[]
odd_list=[]
for i in mixed_numbers:
    if i%2==0:
        even_list.append(i)
    if i%2!=0 :
        odd_list.append(i)

print("The Even List is : ",even_list)
print("The Odd list is : ",odd_list)
