from functools import reduce

# Map Example
print(list(map(lambda x: x*2, [1, 2])))

# Filter Example
print(list(filter(lambda x: x > 1, [1, 2, 3])))

# Reduce Example
print(reduce(lambda x, y: x+y, [1, 2, 3]))
