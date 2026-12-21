# For Loop : Iteration / Repeat instructions over an iterable
# Common function : range()

# Example 1 : Print 0 to 5
for x in range(0 , 6):
    print(x)
    
# Example 2 : Print 1 to 5
for x in range(1 , 6):
    print(x)
    
# Example 3 : Print 1 to 10
for x in range(1 , 11):
    print(x)
    
# Example 4 : Print Hello 5 Times
for x in range(5):
    print("Hello")
    
# Example 5 : Square of Numbers
for x in range(1 , 6):
    print(x * x)
    
#-------------------------------------------------------#

# Multiplication table using for loop : Generate tables

# Example 1 : Table of 2
for x in range(1 , 11):
    print(x * 2)

# Example 2 : Table of 2 using step size
for x in range(2 , 21, 2):
    print(x)

# Example 3 : Table of 5 using step size
for x in range(5 , 51 , 5):
    print(x)

# Example 4 : Table of 3
for x in range(1 , 11):
    print(x * 3)

# Example 5 : Table of 10 using step size
for x in range(10 , 101 , 10):
    print(x)
 
#---------------------------------------------------------#
   
# Range Function - range() : Number sequence / Generate a sequence of integers
# Default start : 0
# Default step : 1

# Three Types of Range

#           Syntax         /        Meaning

# range(stop)              / Stop value
# range(start,stop)        / Starting and stopping values
# range(start,stop,step)   / Starting,stopping and step values

#----------------------------------------------------#

# Range with one Parameter : range(stop)

# Example 1
print(list(range(3)))

# Example 2
print(list(range(5)))

# Example 3
print(list(range(2)))

# Example 4
print(list(range(4)))

# Example 5
print(list(range(0)))

#------------------------------------------------------#

# Range with two parameters : range(start , stop)

# Example 1
print(list(range(1 , 6)))

# Example 2
print(list(range(2 , 5)))

# Example 3
print(list(range(5 , 9)))

# Example 4
print(list(range(10 , 14)))

# Example 5
print(list(range(20 , 23)))

#-------------------------------------------------------#

# Range with three parameters : range(start , stop , step)
# Step : Difference between numbers

# Example 1
print(list(range(2 , 11 , 2)))

# Example 2
print(list(range(5 , 26 , 5)))

# Example 3
print(list(range(3 , 16 , 3)))

# Example 4
print(list(range(10 , 51 , 10)))

# Example 5
print(list(range(1 , 10, 2)))

#-----------------------------------------------------#

# Reverse for loop : Backward repetition / Print numbers in decreasing order
# Step size : Negative (-1 , -2 , -3)

# Example 1 : Print 5 to 1
for x in range(5 , 0 , -1):
    print(x)

# Example 2 : Print 10 to 1
for x in range(10 , 0 , -1):
    print(x)

# Example 3 : Reverse table of 3
for x in range(30 , 0 , -3):
    print(x)

# Example 4 : Reverse table of 5
for x in range(50 , 0 , -5):
    print(x)

# Example 5 : Reverse table of 2
for x in range(20 , 0 , -2):
    print(x)
    
#-----------------------------------------------------#

# Break Statement : Stop / Terminate the loop

# Example 1 : Break before print
for x in range(1 , 6):
    if x == 3:
        break
    print(x)

# Example 2 : Break after print
for x in range(1 , 6):
    print(x)
    if x == 3:
        break

# Example 3 : Break with reverse loop
for x in range(10, 1, -2):
    if x == 4:
        break
    print(x)

# Example 4 : Stop at 5
for x in range(1 , 11):
    if x == 5:
        break
    print(x)

# Example 5 : Stop at 30
for x in range(10 , 51 , 10):
    if x == 30:
        break
    print(x)
    
#------------------------------------------------------#

# Continue Statement : Skip the current iteration 

# Example 1 : Skip 3
for x in range(1 , 6):
    if x == 3:
        continue
    print(x)

# Example 2 : Skip 5 
for x in range(1 , 8):
    if x == 5 :
        continue
    print(x)

# Example 3 : Skip Ever Numbers
for x in range(1 , 11):
    if x % 2 == 0:
        continue
    print(x)

# Example 4 : Skip Odd Numbers
for x in range(1 , 11):
    if x % 2 != 0:
        continue
    print(x)

# Example 5 : Ship 30
for x in range(10 , 51 , 10):
    if x == 30:
        continue
    print(x)
    
#------------------------------------------------------#

# Difference b/w Break & Continue

#        Break         /          Continue

# Stop                 / Skip
# Terminates loop      / Skips current iteration
# No further iterations/ Remaining iterations execute
# Keyword : break      / Keyword : continue

#-------------------------------------------------------#

