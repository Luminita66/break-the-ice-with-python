def check(a: str, b: str)->str:
    if len(a) > len(b):
        return a
    elif len(a) < len(b):
        return b
    else:
        return f'{a}\n{b}'



s1='101'
s2='111'

print(check(s1,s2))

my_lambda = lambda a,b: f'{a}\n{b}' if len(a)==len(b) else f'{a}' if len(a)>len(b) else f'{b}'
print(my_lambda(s1,s2))


