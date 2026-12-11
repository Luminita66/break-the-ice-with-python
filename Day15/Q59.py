try:
    n=int(input('>'))
except ValueError:
    print('Please enter a number')

# (n-1) / n

def comput(n: int)->float:
    res: float = 0.00
    for i in range(1,n+1):
        # print(f'{i} / {i+1}')
        res += i / (i+1)
        # print(res)

    return res

print(f'{comput(n)}')


