class American():
    def __init__(self,name = None,age = None,nationality = 'American'):
        self.name=name
        self.age=age
        self.nationality = nationality

    @staticmethod
    def print_nationality(nationality):
        print(nationality)

American().print_nationality('Italian')

obj = American()
obj.print_nationality('Romanian')