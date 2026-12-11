import math


class Circle():
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        return math.pi*self.radius**2

o = Circle(2)
print(o.area())
