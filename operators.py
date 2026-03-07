#arithmetic operators
a = 5
b = 2
# sum = a + b
# print(sum)
print(a + b)
print(a - b)
print(a * b)
print(a / b) #division always returns a floating point number
print(a // b) #floor division -> returns the quotient without the remainder, rounded down to the nearest integer
print(a % b) #modulo operator -> results in the remainder of the division
print(a ** b) #exponentiation -> a^b


#relational operators
x = 50
y = 20

print(x == y) # == is the equality operator, it checks if the values of x and y are equal and returns True or False accordingly
print(x != y) # != is the not equal operator, it checks if the values of x and y are not equal and returns True or False accordingly
print(x >= y) # >= is the greater than or equal operator, it checks if the value of x is greater than or equal to the value of y and returns True or False accordingly
print(x > y) # > is the greater than operator, it checks if the value of x is greater than the value of y and returns True or False accordingly
print(x <= y) # <= is the less than or equal operator, it checks if the value of x is less than or equal to the value of y and returns True or False accordingly
print(x < y) # < is the less than operator, it checks if the value of x is less than the value of y and returns True or False accordingly


# assignmnet operators
num = 10
# num = num + 10
num += 10 # this is a shorthand for num = num + 10
print("num :", num)


#logical operators
p = 50
q = 30
print(not (p > q))
print(not True)
print(not False)

val1 = True
val2 = False
print("or Operator:", val1 or val2) # returns True if either val1 or val2 is True, otherwise returns False
print("and Operator:", val1 and val2) # returns True if both val1 and val2 are True, otherwise returns False

print(p==q or p>q)