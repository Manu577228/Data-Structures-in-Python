# defaultdict provides default values for missing keys.

# Imported from collections. You specify a default factory function that supplies default values.

from collections import defaultdict

dd = defaultdict(int)

dd['a'] += 1
dd['b'] += 2

print(dd)


