class Shape():
    def __init__(self,x = 0):
        pass
    def area(self):
        return 0

class Square(Shape):
    def __init__(self,x):
        super().__init__(self) # equivalent to Shape.__init__(self)
        self.length=x

    def area(self):
        return self.length**2

o = Shape()
s = Square(4)
print(o.area())
print(s.area())
raise RuntimeError('something wrong')