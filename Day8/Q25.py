class MyClass():
    def __init__(self, _p = None):
        self.p = _p
    def __str__(self):
        return f'{self.p}'

obj1 = MyClass()
obj1.p = 'Test1'
print(obj1)
obj2 = MyClass('Test2')
print(obj2)

