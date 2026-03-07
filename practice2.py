#Q1. WAP to input user's first name & print its length.
# name = input("Enter your first name:")
# length = len(name)
# print("The length of your first name is:",length)


# --------------------------------------------------------------------------------------
#Q2. WAP to find the occurrence of '$' in a string.
# str = input("Enter a string:")
# count = 0
# for i in str:
#   if i == '$':
#     count += 1
# print("The occurrence of '$' in the string is:",count)

str = input("Enter a string:")
print("The occurrence of '$' in the string is:",str.count('$'))



# --------------------------------------------------------------------------------------
#Q3. WAP to check if a number entered by the user is odd or even.
# num = int(input("Enter a number:"))
# if num%2 == 0:
#   print(num,"is an even number")
# else:
#   print(num,"is an odd number")


# --------------------------------------------------------------------------------------
#Q4. WAP to find the greatest of 3 numbers entered by the user.
# a = int(input("Enter first number:"))
# b = int(input("Enter second number:"))
# c = int(input("Enter third number:"))
# if a>b and a>c:
#   print(a,"is the greatest number")
# elif b>c:
#   print(b,"is the greatest number")
# else:
#   print(c,"is the greatest number")

# --------------------------------------------------------------------------------------
#Q5. WAP to check if a number is a multiple of 7 or not.
# num = int(input("Enter a number:"))
# if num%7 == 0:
#   print(num,"is a multiple of 7")
# else:
#   print(num,"is not a multiple of 7")