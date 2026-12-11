from operator import itemgetter

li = []
while True:
    line = input('>')
    if line:
        li.append(tuple(line.split(',')))
    else:
        break

print(li)
li.sort(key=itemgetter(0,1,2))

print(li)
