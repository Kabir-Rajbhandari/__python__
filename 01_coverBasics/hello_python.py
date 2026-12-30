# single-line comment
# import system module to get the installed version of python

import sys

print ("Hello World");
print (sys.version);
print (sys.platform);

if 5 > 2:
# shows error if the indentation is not given..
    print ("Five is greater than two !");

# define function

# parameters
def my_function(n):
    print(f"Hello from my_function with argument: {n}");

    # print without a new line
    # Note: to print multiple words on the same line, use end=" " in the print statement

    print("Hello",end=" ");
    print ("World")

my_function("Python is awesome !");
# passing arguments to the function

# function is accessible from other files if it is imported as a module in that file but variables are not accessible from other files if they are not defined as global variables in that file.
userOne = "John";
userTwo = "Jane";
userThree = "Jack";
