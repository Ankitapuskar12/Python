# Functions : Reusable code / Avoid repetition 
# Keyword : def
# Calling : Function name with parentheses

#Example 1
def hello():
    print("Hello")
hello()

#Example 2
def add():
    print(10 + 5)
add()

#Example 3
def subtract():
    print(20 - 5)
subtract()

#Example 4
def multiply():
    print(5 * 5)
multiply()

#Example 5
def welcome():
    print("Welcome to python")
welcome()

#------------------------------------------------------#

# Calculator Function - (x,y): Parameters

def Calculator(x , y):
    print(x + y)
    print(x - y)
    print(x * y)
    print(x / y)
    print(x % y)
Calculator(12 , 4)
Calculator(-8 , 5)
Calculator(9.5 , 3.2)
Calculator(-6 , -2)
Calculator(6.2 , 2)