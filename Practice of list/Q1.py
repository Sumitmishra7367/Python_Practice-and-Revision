# Ek list me 10 numbers hai, uska sum aur average nikalna.

numbers = [12, 45, 67, 23, 89, 5, 34, 67, 90, 11]
total=0
for i in numbers:
    total+=i
average=total/len(numbers)

print("Sum fo all Digits ",total)
print("average : ",average)

