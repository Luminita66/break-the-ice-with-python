# only even numbers
print(list(filter(lambda j: True if j % 2 == 0 else False,[*range(1,11)])))
# square of the even numbers
print(list(map(lambda i: i**2, list(filter(lambda j: True if j % 2 == 0 else False,[*range(1,11)])))))
