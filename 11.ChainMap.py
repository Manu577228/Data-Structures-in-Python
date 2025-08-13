# A ChainMap groups multiple dictionaries together into a single view without creating a new dictionary. 
# It searches keys in the order the dictionaries are passed.

# ChainMap is useful when you want to combine multiple mappings but still keep them separate. 
# When looking up a key, Python checks each dictionary in the order they appear until it finds a match.

from collections import ChainMap

dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c': 4}

cm = ChainMap(dict1, dict2)

print("Value of 'a':", cm['a'])
print("Value of 'b':", cm['b'])
print("Value of 'c':", cm['c'])

cm['b'] = 10
print("Updated dict:", dict1)

