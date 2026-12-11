def divbyzero(num) -> any:
    try:
         res = num / 0
    except ZeroDivisionError as er:
        print('Error: ',er)
    finally:
        res = None
    return res

print(divbyzero(1))