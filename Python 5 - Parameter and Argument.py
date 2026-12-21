# Function definition : def add(x,y): / def greet(name):
# Function call : add(10,5) / greet("Ankita")
# Parameters : x,y / name
# Arguments : 10,5 / "Ankita"

#Example 1
def add():
    print(10 + 5)
add()

#Example 2
def greet():
    print("Ankita")
greet()

#Example 3
def age():
    print(24)
age()

#Example 4
def mul(x , y):
    print(x * y)
mul(3 , 4)

#Example 5
def price(p):
    print(p)
price(1000)

#---------------------------------------------------#

# Difference b/w print() & return

#       print()     /       return

# Displays value    / Sends value back
# Built in function / Keyword
# Shows output      / Ends function
# Returns None      / Returns specified value

#---------------------------------------------------#

#Example 1
def add():
    return 10 + 5
print(add())

#Example 2
def name():
    return "Ankita"
print(name())

#Example 3
def number():
    return 100
x = number()
print(x)

#Example 4
def multiply():
    return 5 * 5
x = multiply()
print(x + 5)

#Example 5
def greet():
    print("Hello")
x = greet()
print(x)