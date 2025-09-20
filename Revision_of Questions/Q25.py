#print length of even numbers and odd numbers to given list 
numbers=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,]
even_count=0
odd_count=0

for i in numbers:
    if i%2==0:
        even_count+=1
    elif i%2!=0:
        odd_count+=1
print(even_count)
print(odd_count)