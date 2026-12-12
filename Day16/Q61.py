def fibo(n: int)->int:
    if n<2:
        return n
    return fibo(n-2) + fibo(n-1)

n = int(input('Enter a number: '))
print(fibo(n))
l = [str(fibo(i)) for i in range(0,n+1)]
print(','.join(l))