import array as ar
from typing import Any

import numpy as np

x = 3
y = 5
x, y = map(int, input('Enter number and roes and columns separated by comma: ').split(','))

# a1 = ar.array('i', [0] * x)
# a2 = ar.array('i', [0] * y)
# print(a1)
# print(a2)

print('Using list of arrays:')
a = [ar.array('i', [0] * y) for j in range(x)]
for i in range(x):
    for j in range(y):
        a[i][j] = i * j
        print(a[i][j], end=" ")
    print('\n')
#print(a)

print('Using a list of a list comprehension')
m=[[i*j for j in range(y)] for i in range(x)]
print(f'{m} \n')

print('Using numpy array')
np_arr = np.zeros((x,y), dtype=int)
for i in range(x):
    for j in range(y):
        np_arr[i][j] = i * j
        print(np_arr[i][j], end=" ")
    print('\n')
