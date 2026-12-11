
d = {}
fct = lambda k: {k: k ** 2}
for i in range(1,21):
    d.update(fct(i))
print(d)

print(dict(map(lambda k: (k, k ** 2),[*range(1,21)])))
