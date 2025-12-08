class Point:
    __slots__ = ('x', 'y')
    
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __repr__(self):
        return f"Point({self.x}, {self.y})"

p = Point(3, 4)
print("Point created:", p)
print("x =", p.x, "y =", p.y)

p.z = 5 # will return an error