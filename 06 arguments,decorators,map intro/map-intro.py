# def map(f, lst):
#     lst2 = []
#     for elem in lst:
#         lst2.append(f(elem))
#     return lst2
    
lst = [1, 2, 9, 2, -3, 2, 5]
print(list(map(lambda a: a * a, lst)))
print(map(lambda a: -a, lst))
names = ["Michael", "Albert"]
print(map(str.upper, names))
