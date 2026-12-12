class Vector2D:

    def __init__(self, x, y):
        self.x = x
        self.y = y
        
    def __str__(self):
        return f"<{self.x}, {self.y}>"
       
    def __add__(self, v):
        return Vector2D(self.x + v.x, self.y + v.y)
        
v1 = Vector2D(1, 2)
v2 = Vector2D(2, 3)
# v3 = v1.add(v2)
v3 = v1 + v2
print(v3)