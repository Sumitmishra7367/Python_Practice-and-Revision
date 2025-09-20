# Ek list ke andar sabse bada aur chhota element find karna.
numbers = [12, 45, 67, 23, 89, 5, 34, 67, 90, 11]

maximum=numbers[0]
for i in numbers:
    if i >maximum:
        maximum=i
print(maximum)


minimum=numbers[0]
for j in numbers:
    if j<minimum:
        minimum=j
print(minimum)