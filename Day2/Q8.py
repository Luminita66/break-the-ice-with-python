input_list = [wrd for wrd in input('Enter a a comma separated sequence of words: ' ).split(',')]
print(','.join(input_list))
input_list.sort()
print(','.join(input_list))