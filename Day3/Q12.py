def check(s: str):
    o = [c for c in s]
    r = [c for c in s if int(c) % 2 == 0]
    return len(o) == len(r)

print(','.join([str(n) for n in range(1000,3001) if check(str(n))]))


