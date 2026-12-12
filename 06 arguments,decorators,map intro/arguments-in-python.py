def difference(a1, a2):
    return a2 - a1
    
difference(a2=10, a1=20)   

def fullname(firstname, lastname=""):
    return " ".join([firstname, lastname])
    
print(fullname(firstname="Mikhail", lastname="A"))
print(fullname(firstname="Mikhail"))
print(fullname("Mikhail"))


def multiple_sum():
    pass

# 1st option

def multiple_sum(collection):
    s = 0
    for number in collection:
        s =+ number
    return s

multiple_sum((1, 2))
multiple_sum((1, 2, 3, 4))
multiple_sum((6, 2, 4, 2, 1, -1))

# 2nd option

def multiple_sum(*args):
    s = 0
    for number in args:
        s =+ number
    return s

multiple_sum(1, 2)
multiple_sum(1, 2, 3, 4)
multiple_sum(6, 2, 4, 2, 1, -1)

def f(**kwargs):
    for k in kwargs:
        print(k)
        print(kwargs[k])
    
f(a=2, b=3, name="Hello!", answer=False)
f(par="Device")