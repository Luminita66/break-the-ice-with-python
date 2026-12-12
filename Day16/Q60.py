def func(n: int):
    if n<1:
        return n
    else:
        return func(n-1) + 100

n = int(input('n = '))
print(func(n))

