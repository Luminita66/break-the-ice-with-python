print([i**2 for i in range(1,21)])
print([i**2 for i in range(1,21)][:5])
print([i**2 for i in range(1,21)][-5:])
print([i**2 for i in range(1,21)][5:])
print([i**2 for i in range(1,21)][5:])

print(tuple((i**2 for i in range(1,21))))