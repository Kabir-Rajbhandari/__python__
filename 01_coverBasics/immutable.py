# Immutable vs Mutable Objects in Python

"""
- Immutable objects cannot be changed after creation in the memory reference, new memory reference is created for the new value assigned to the variable. And in Python their is an automatic garbage collection for the old memory reference if it is not being used by any other variable it will be removed from the memory.
- Mutable objects can be changed after creation
-
- Data Types in Python:
i. Immutable Data Types: Integer, String, Floating Point Numbers, Boolean, Tuple, Frozen Set, Bytes,
ii. Mutable Data Types: List, Set, Dictionary, Array, ByteArray, User-defined classes

"""

# examples:
age = 35

name = "Collection"

name = "Changeable Value"
print (f"Name: {name}, Age: {age}")


x = 10
y = 20
x = 15

print (x)
print (y)

