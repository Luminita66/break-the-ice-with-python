import builtins
import inspect

while True:
    fct_name = input('List documentation for built-in Python function named: ')

    if not fct_name:
        break

    try:
        fn = getattr(builtins, fct_name)
        print(f'    {fct_name}():\n {fn.__doc__}\n')
        print('    '+'.' * 25)
        print(f'    {fct_name}(): {inspect.getdoc(fn)}\n')
    except AttributeError:
        print(f'    "{fct_name}" is not a built-in function')
    print('-'*25)



