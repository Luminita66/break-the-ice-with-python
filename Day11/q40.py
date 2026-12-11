ans:str = input('>').strip().capitalize()
fct = lambda s: s if str(s) == 'Yes' else 'No'
print(fct(ans))
