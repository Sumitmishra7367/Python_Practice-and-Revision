#Q13. find count of each data type

mixed_list = [10, 3.14, 'hello', True, None, [1, 2], {'a': 1}, (5, 6), 20, False, 'world']
type_count={}
for i in mixed_list:
    t=type(i).__name__
    if t in type_count:
        type_count[t]+=1
    else:
        type_count[t]=1

print(type_count)