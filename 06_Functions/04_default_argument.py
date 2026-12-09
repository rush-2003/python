def multiply(a, b=0):
    x = a * b
    print(x)
    
    
multiply(7,8)
multiply(10)
multiply(8)

# - *args: Collects positional arguments into a tuple.
# - **kwargs: Collects keyword arguments into a dictionary.
# Syntax is *args, **kwargs — inplace of args and kwargs we can write anything but astericks are important

# Note:
# If we have a list/tuple [a, b, c]
# and we want to unpack it: a, b, c
# Then we do *list_name

# Similarly
# If we have a dictionary {key1: value1, key2:value2}
# And we want to unpack it as value1, value2
# Then we do **dictionary_name