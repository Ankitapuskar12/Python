# Function Without Parameter and Without Return Value

#Example 1
def addA():
    print(9 + 9)
addA()
addA()
addA()

#Example 2
def greet():
    print("Good Morning")
greet()

#Example 3
def sub():
    print(20 - 10)
sub()

#Example 4
def mul():
    print(5 * 4)
mul()

#Example 5
def div():
    print(20 / 5)
div()

#-----------------------------------------------------#

# Function With Parameter and Without Return Value

#Example 1
def addB(x , y):
    print(x + y)
addB(12 , 4)
addB(5 , 9)
addB(89 , 78)

#Example 2
def sub(x , y):
    print(x - y)
sub(20 , 5)

#Example 3
def mul(x , y):
    print(x * y)
mul(5 , 4)

#Example 4
def div(x , y):
    print(x / y)
div(20 , 5)

#Example 5
def greet(name):
    print("Hello" , name)
greet("Ankita")

#-----------------------------------------------------#

# Function Without Parameter and With Return Value

#Example 1
def add():
    return 10 + 5
print(add())

#Example 2
def sub():
    return 20 - 5
print(sub())

#Example 3
def mul():
    return 5 * 5
print(mul())

#Example 4
def div():
    return 20 / 4
print(div())

#Example 5
def name():
    return "Ankita"
print(name())

#------------------------------------------------------#

#Function With Parameter and With Return Value

#Example 1
def addC(x , y):
    return x + y
a = addC(12 , 3)
print(a)
print(a + a)
print(a + a + a)

#Example 2
def sub(x , y):
    return x - y
print(sub(20 , 5))

#Example 3
def mul(x , y):
    return x * y
print(mul(5 , 5))

#Example 4
def div(x , y):
    return x / y
print(div(20 , 4))

#Example 5
def mod(x , y):
    return x % y
print(mod(10 , 3))
