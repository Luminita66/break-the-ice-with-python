class MySquare():
    def __init__(self,n):
        self.n=n

    def calc(self) -> int:
        return self.n**2

obj = MySquare(5)
print(obj.calc())