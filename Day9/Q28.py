def sum_str(a:str, b:str) -> int:
    return int(a) + int(b)

print(sum_str('10','8'))

lambda_sum_str = lambda a,b: int(a) + int(b)
print(lambda_sum_str('10','8'))