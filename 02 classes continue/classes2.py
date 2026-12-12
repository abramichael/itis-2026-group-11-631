class A:
    n = 0
    def __init__(self):
        self.x = 100
        A.n += 1

print(A.n)        
a1 = A()
print(A.n)
a2 = A()
print("A.n = " + str(A.n))
print("a1.n = " + str(a1.n))
print("a2.n = " + str(a2.n))
print()
a1.n = 100
print("A.n = " + str(A.n))
print("a1.n = " + str(a1.n))
print("a2.n = " + str(a2.n))
# ===============================

a3 = A()

a3.x = 2
a3.y = 3

def f(o):
    print(o.x + o.y)

f(a3)

a3.a = 10
a3.b = 20
def g(o):
    print(o.a + o.b)
 
g(a3)