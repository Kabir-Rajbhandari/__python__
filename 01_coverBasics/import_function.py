"""
    Multi-line comment for 
"""

# import the function from hello_python.py file
# core syntax 
# specific function import from a module
from hello_python import my_function;
import os;

# reloading the module to reflect the changes made in the module file after it has been imported in this file.
#from importlib import reload;


import hello_python as hp;

# check the current working directory
print(os.getcwd());


my_function("Here is the output from the imported function in hello_python.py !");


# more on basics:
print ("Printing..");

print (2 + 3);

print ("Hello" * 3); # HelloHelloHello


# for loop

c = "Python";

for i in c:
    print(i);


hp.my_function("This one is also valid, but we are using the alias hp to call the function from hello_python.py file !");

print (hp.userOne);