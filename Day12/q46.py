class American():
    def __init__(self,name = None,age = None,nationality = 'American'):
        self.name=name
        self.age=age
        self.nationality = nationality

    @staticmethod
    def print_nationality(nationality):
        print(nationality)

class NewYorker(American):
    pass

o = American()
q = NewYorker()

print(o)
print(q)