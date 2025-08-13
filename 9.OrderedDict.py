# OrderedDict remembers the insertion order of keys.

# Imported from collections. Normal dicts in Python 3.7+ also maintain order, but OrderedDict has extra features.

from collections import OrderedDict

od = OrderedDict()
od['a'] = 1
od['b'] = 2
od['c'] = 3

print(od)


