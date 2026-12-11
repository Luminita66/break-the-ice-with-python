from operator import concat
from urllib import error


def compute(a: str) -> int:
    return int(a) + int(a + a) + int(a + a + a) + int(a + a + a + a)


try:
    a = input('Digit>')
    dig = int(a)
    print(compute(a))
except ValueError:
    print('Error')
