def checknegative(f):
    def wrapper(a, b):
        if isinstance(a, int) and isinstance(b, int):
            return f(a, b)
        else:
            return None
    return wrapper

@checknegative
def add(a, b):
    return a + b        
#add = checknegative(add)
    
#print(add("s", "t"))
   
@checknegative    
def sub(a, b):
    return a - b

@checknegative
def mult(a, b):
    return a * b

@checknegative    
def div(a, b):
    return a / b
