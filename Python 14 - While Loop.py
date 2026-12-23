# While loop : Conditional repetition / Repeat while a condition is true

# Example 1 : Print 1 to 5
x = 1
while x <= 5:
    print(x)
    x = x + 1

# Example 2 : Print 5 to 1
x = 5
while x >= 1:
    print(x)
    x = x - 1

# Example 3 : Table of 2
x = 1
while x <= 10:
    print(x * 2)
    x = x + 1

# Example 4 : Print even numbers
x = 2
while x <= 10:
    print(x)
    x = x + 2

# Example 5 : Print odd numbers
x = 1
while x <= 10:
    print(x)
    x = x + 2
    
# Example 6 : Print Hello 3 times
x = 1
while x <= 3:
    print("Hello")
    x = x + 1
    
#-------------------------------------------------------#

# Difference b/w for loop & while loop

#           For Loop            /           While Loop

# Iterable-based                / Condition based
# Often known iterations        / Often unknown iterations
# Uses for                      / Uses while
# Commonly uses range()         / Uses a condition
# Gets next value automatically / May require manual update

#-------------------------------------------------------#

# Reverse while loop : Backward repetition

# Example 1 : Print 4 to 1
i = 4
while i >= 1:
    print(i)
    i = i - 1
    
# Example 2 : Print 5 to 1
i = 5
while i >= 1:
    print(i)
    i = i - 1
    
# Example 3 : Print 10 to 1
i = 10
while i >= 1:
    print(i)
    i = i - 1
    
# Example 4 : Reverse even numbers
i = 10
while i >= 1:
    print(i)
    i = i - 2
    
# Example 5 : Reverse odd numbers
i = 9
while i >= 1:
    print(i)
    i = i - 2
    
#-----------------------------------------------------#
    
# Multiplication table using while loop : Multiplication

# Example 1 : Table of 2 using multiplication
q = 1
while q <= 10:
    print(q * 2)
    q = q + 1
    
# Example 2 : Table of 2 Using Increment 
q = 2
while q <= 20:
    print(q)
    q = q + 2
    
# Example 3 : Table of 3
q = 1
while q <= 10:
    print(q * 3)
    q = q + 1
    
# Example 4 : Table of 5
q = 5
while q <= 50:
    print(q)
    q = q + 5

# Example 5 : Table of 10
q = 10
while q <= 100:
    print(q)
    q = q + 10
    
#-------------------------------------------------------#
    
# Reverse multiplication table

# Example 1 : Reverse table of 5
p = 50
while p >= 5:
    print(p)
    p = p - 5
    
# Example 2 : Reverse table of 3
p = 30
while p >= 3:
    print(p)
    p = p - 3
    
# Example 3 : Reverse table of 2
p = 20
while p >= 2:
    print(p)
    p = p - 2
    
# Example 4 : Reverse table of 4
p = 40
while p >= 4:
    print(p)
    p = p - 4
    
# Example 5 : Reverse table of 10
p = 100
while p >= 10:
    print(p)
    p = p - 10

#-------------------------------------------------------#

# Break Statement in while loop : Stop

# Example 1 : Break after print
a = 1
while a <= 5:
    print(a)
    if a == 2:
        break
    a = a + 1
    
# Example 2 : Break before print
a = 1
while a <= 5:
    if a == 4:
        break
    print(a)
    a = a + 1
    
# Example 3 : Break with reverse loop
a = 5
while a >= 1:
    print(a)
    if a == 3:
        break
    a = a - 1
    
# Example 4 : Break at 5
a = 1
while a <= 10:
    if a == 5:
        break
    print(a)
    a += 1
    
# Example 5 : Break at 30
a = 10
while a <= 50:
    if a == 30:
        break
    print(a)
    a = a + 10
    
# Continue statement in while loop : Skip

# Example 1 : Skip number 3
i = 1
while i <= 5:
    if i == 3:
        i = i + 1
        continue
    print(i)
    i = i + 1
    
# Example 2 : Skip number 2
i = 1
while i <= 5:
    if i == 2:
        i = i + 1
        continue
    print(i)
    i = i + 1
    
# Example 3 : Skip number 5
i = 1
while i <= 7:
    if i == 5:
        i = i + 1
        continue
    print(i)
    i = i + 1
    
# Example 4 : Skip even numbers
i = 1
while i <= 10:
    if i % 2 == 0:
        i = i + 1
        continue
    print(i)
    i = i + 1
    
# Example 5 : Skip odd numbers
i = 1
while i <= 10:
    if i % 2 != 0:
        i = i + 1
        continue
    print(i)
    i = i + 1
    
#------------------------------------------------------#

# Difference b/w Break & Continue

#Break/Continue

#               Stop                 /                  Skip
# Terminates loop                    / Skips current iteration
# Remaining iterations not executed  / Remaining iterations can execute
# Break                              / Continue