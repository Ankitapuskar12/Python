# Logical Operators : Combine or reverse condition
# Boolean Output : True or False when used with Boolean Conditions

#----------------------------------------------------#

# AND Operator (and) 
# True : Both condition are true
# False : Any condition is false

#Example 1
print(2 == 2 and 1 != 0)

#Example 2
print(2 == 1 and 1 != 0)

#Example 3
print(2 == 2 and 1 != 1)

#Example 4
print(2 == 1 and 1 != 1)

#Example 5
print(10 > 5 and 20 > 10)

#-------------------------------------------------#

# OR Operator (or)
# True : At least one condition is true
# False : Both conditions are false

#Example 1
print(1 == 1 or 2 == 2)

#Example 2
print(1 == 1 or 2 == 1)

#Example 3
print(1 == 0 or 2 == 2)

#Example 4
print(1 == 0 or 2 == 1)

#Example 5
print(10 > 5 or 20 < 10)

#---------------------------------------------------#

# NOT Operator (not) : True -> False / False -> True

#Example 1
print(not(3 == 3))

#Example 2
print(not(1 == 3))

#Example 3
print(not True)

#Example 4
print(not False)

#Example 5
print(not(10 > 5))