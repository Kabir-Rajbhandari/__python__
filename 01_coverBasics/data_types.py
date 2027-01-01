# Data Types / Object Types in Python:
"""
    1. Number: 1234, 3.145, 3+4j (Complex), 0b111, Decimal(), Fraction()
    2. List: [1, 2, 3], ['a', 'b', 'c'], [1, 'a', 2.5], ['1', 'a', 2.5], list(range(6))
    3. String: 'spam', "Bob's", b'a\x01', u'sp\xc4m'
    4. Set: Set, Frozen Set
    5. Dictionary: {'key': 'value'}, {1: 2, 3: 4}
    6. Tuple: (1, 2, 3), ('a', 'b', 'c'), (1, 'a', 2.5) namedtuple('Point', ['x', 'y'])
    7. Boolean: True, False
    8. Dictionary: {'key': 'value'}, {1: 2, 3: 4}
    9. Set: {1, 2, 3}, {'a', 'b', 'c'}, set(range(6)) => unique values only, unordered collection of data types
    10. None: NoneType => represents the absence of a value or a null value
    
    Functions, Modules, Classes, Objects

    Advanced Data Types:
    1. Decorators, Generators, Iterators, Context Managers, Coroutines, Async/Await, MetaProgramming 


    File Mechanism: packages/modules
    1. File: open(), close(), read(), write(), seek(), tell(), flush()

Bracket Types:
    1. Parentheses: () => used for Tuples, Function Calls, and Grouping Expressions
    2. Square Brackets: [] => used for lists, indexing, and slicing
    3. Curly Braces: {} => used for dictionaries and sets
"""

# 1. Immutable Data Types: Integer, String, Floating Point Numbers, Boolean, Tuple, Frozen Set, Bytes,
# 2. Mutable Data Types: List, Set, Dictionary, Array, ByteArray, User Defined classes

import math as m
import random as r

def main():
    userName = "John the don"
    # single colon on the [:-1] slice means to take all the characters from the beginning of the string up to (but not including) the last character. The -1 index refers to the last character in the string, so this slice effectively removes the last character from the string.
    print (userName [:-1])
    userAge = 20
    userHeight = 5.7
    canDrive = True
    myList = [1,2,3,['a','b','c']]
    print (len(myList))
    myTuple = (1,2,3,4,5)
    print (myTuple[3])

    myDict= {'id': 1, 'name': 'John', 'age': 20}

    print (myList[3][2])
    print (myDict['name'])

    userInput = eval(input("Enter the first number: "))
    userInput2 = eval(input("Enter the second number: "))

    print (f"Sum of {userInput} and {userInput2} is: {userInput + userInput2}");

    print(r.random())
    print (r.choice(['a','b','c','d','e']))
    print(m.pi)
    print(m.sqrt(16))

    # len() function returns the number of items in an object.
    print(len(userName))

    print (userName[0])

    # reverse the string using slicing
    print (userName[::-1])

    # raise an error because String is immutable data type
    # userName [0] = 'K'
    # print(userName)

    print (userName[1:3])
    # shows all the attributes and methods of the object
    print (dir(userName))


    # understanding of the mutable and immutable
    # because list is mutable data type.
    l1 = [1,2,3]
    l2 = l1
    print (l1) # // [1,2,3]
    print (l2) # // [1,2,3]

    # now changin the value of l1
    l1[2] = 11
    print (l1) # // [1,2,11]
    print (l2) # // [1,2,11] => l2 is also changed because l2 is pointing to the same memory location as l1

    # similarly,
    p1 = ['a','b','c']
    p2 = p1 

    p2 = ['a','b','c'] # // p2 is now pointing to a new memory location and not the same as p1 but the value is same as p1 the pointing memory location is different for p1 and p2, so if we change the value of p1, it will not affect p2 and vice versa.

    p1[2] = 'zz'
    print (p1) # // ['a','b','zz']
    print (p2) # // ['a','b','c']

    # but incase of immutable data type, the value is not changed but a new memory location is created for the new value and the variable is pointing to the new memory location and not the old one.

    a = "hello"
    b = a
    a = "world"
    print (a) # world
    print (b) # hello

    num1 = 123
    num2 = num1
    num1 = 456
    print (num1) # 456
    print (num2) # 123

    # incase of copy

    h1 = [7,8,9]
    h2 = h1[:] #basically, h2 is a copy of h1 and not pointing to the same memory location as h1 from the very first position to end i.e. [7,8,9] now

    h1[2] = 99
    print (h1) # [7,8,99]
    print (h2) # [7,8,9] => h2 is not changed because h2 is a copy of h1 and not pointing to the same memory location as h1

    # for copy we can use the package/module import copy and use the copy() function to create a copy of the object and not pointing to the same memory location as the original object. and also deepCopy is their for nested list copy part.

    # == operator and is operator are different in python, == operator checks the value of the object and is operator checks the memory location of the object.

    n = [1,2,3]
    o = n
    print (n == o) # True => because the value of n and o is same
    print (n  is o) # True => because n and o are pointing to the same memory location

    #but, however

    o = [1,2,3]
    print ( n == o) # True => values are same
    print (n is o) # False => because n and o are pointing to different memory locations even though the values are same but the memory locations are different.

main();


# Internal Working of Python:
""" 
- ref_count: Python uses reference counting to keep track of the number of references to an object in memory. When an object's reference count drops to zero, it is automatically deallocated and its memory is freed.
- garbage collector: Python has a built-in garbage collector that automatically manages memory by identifying and freeing objects that are no longer in use. The garbage collector uses a technique called "mark-and-sweep" to identify and collect objects that are no longer reachable from the program's root set of references.
- suppose a = 10, 
    - when we assign a variable to 10, (each and every variable value assigned data type is stored in memory not in variable which means the variables doesnot know about the data type whether it's int, string, boolean etc. as only the value know it's data type as taking example of a = 10, the value 10 is only know it's data type as interger) which means we can't assign the data type to the variable but we can assign the value to the variable and the value will know it's data type.
- in python, int and string value are remove lately by garbage collector as the value can be used later on garbage collector lately remove the Int and String value from memory but can able to forcefully remove the value from memory
"""