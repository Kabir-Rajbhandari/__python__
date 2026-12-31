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
    userName = "John the don";
    userAge = 20;
    userHeight = 5.7;
    canDrive = True;
    myList = [1,2,3,['a','b','c']];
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

main();