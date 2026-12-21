# Conditional Statements : Decision-making / Execute code based on conditions

# If Statement : Condition checking / Only when condition is true

#Example 1
age = 20
if age >= 18:
    print("Eligible")

#Example 2
num = 10
if num > 0:
    print("Positive")

#Example 3
marks = 80
if marks >= 50:
    print("Pass")

#Example 4
num = 10
if num % 2 == 0:
    print("Even")

#Example 5
price = 1000
if price >= 500:
    print("Discount available")
    
#-------------------------------------------------------#

# If-Else Statement : Two choices
# If : True condition
# Else : False condition

#Example 1
age = 16
if age >= 18:
    print("Eligible")
else:
    print("Not Eligible")

#Example 2
num = 7
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

#Example 3
marks = 35
if marks >= 50:
    print("Pass")
else:
    print("Fail")

#Example 4
password = "1234"
if password == "1234":
    print("Login Successful")
else:
    print("Wrong Password")

#Example 5
balance = 500
if balance >= 1000:
    print("Withdraw")
else:
    print("Insufficient balance")
    
#----------------------------------------------------#

# If-Elif-Else Statement : Multiple choices / First true condition only
# If : First condition
# Elif : Next condition
# Else : Default condition

#Example 1 : Discount Calculator
numT = -17
if numT > 0 and numT <= 5:
    print("10 % discount")
elif numT > 5 and numT <= 10:
    print("20 % discount")
elif numT > 10:
    print("30 % discount")
else:
    print("Incorrect input")

#Example 2 : Grade Calculator
marks = 60
if marks > 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 65:
    print("Grade C")
else:
    print("Please try again...")

#Example 3 : Positive, Negative or Zero
num = -10
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

#Example 4 : Age Category
age = 25
if age < 13:
    print("Child")
elif age < 20:
    print("Teenager")
else:
    print("Adult")

#Example 5 : Traffic Signal
color = "red"
if color == "red":
    print("Stop")
elif color == "yellow":
    print("Wait")
elif color == "green":
    print("Go")
else:
    print("Invalid color")
    
#-----------------------------------------------------#

# Difference b/w Multiple If & If-Elif-Else

#         Multiple If       /           If-Elif-Else

# Independent conditions    / Connected conditions
# Checks every condition    / Stops after first true condition
# Multiple outputs possible / Single branch executes

#------------------------------------------------------#

#Example 1
marks = 95
if marks > 90:
    print("Grade A")
if marks >= 75:
    print("Grade B")
if marks >= 65:
    print("Grade C")

#Example 2
marks = 95
if marks > 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 65:
    print("Grade c")
    
#-----------------------------------------------------#

# Ternary Operator : Short condition / Write if-else in one line
# Syntax : Statement 1 if Condition else Statement 2

#Example 1 : Greater Number
q = 6
r = 30
print("q is greater") if q > r else print("r is greater")

#Example 2 : Driving Eligibility
age = 18
e = "can drive" if age >= 18 else "cannot drive"
print(e)

#Example 3: Even or Odd
num = 10
result = "Even" if num % 2 == 0 else "Odd"
print(result)

#Example 4 : Pass or Fail
marks = 30
result = "Pass" if marks >= 50 else "Fail"
print(result)

#Example 5 : Maximum Number
a = 20
b = 10
result = a if a > b else b
print(result)

#------------------------------------------------------#

# Difference b/w Assignment & Comparison Operator

#       =       /       ==

# Assignment    / Comparison
# Store value   / Compares value
# x = 10        / x == 10

#Example 1
x = 10
print(x == 10)

#Example 2
a = 20
print(a == 10)

#Example 3
name = "Ankita"
print(name == "Ankita")

#Example 4
age = 24
print(age == 20)

#Example 5
marks = 90
print(marks == 90)