class IsDivBySeven:

    def gnrator(self, _n):
        for i in range(0,_n+1):
            if i % 7 == 0:
                yield i


obj = IsDivBySeven()
li = [i for i in obj.gnrator(int(input('>')))]
print(li)

