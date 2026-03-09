#Q1. Print numbers from 1 to 100.
# i = 1
# while i<=100:
#   print(i)
#   i = i + 1

#Q2. Print numbers from 100 to 1.
# i = 100
# while i >= 1:
#   print(i)
#   i = i - 1

#Q. Print the multiplication table of a number n.
# n = int(input("Enter a number: "))
# i = 1
# while i <= 10:
#   print(n,"*",i,"=",n*i)
#   i += 1


#Q3. Print the elements of the following list using a loop:
# list1 = [1,4,9,16,25,36,49,64,81,100]
# i = 0
# while i < len(list1):
#   print(list1[i])
#   i = i + 1

#Q4. Search for a number x in this tuple using loop:
# tup = (1,4,9,16,25,36,49,64,81,100)
# x = int(input("Enter a number in the range 1 to 100: "))
# i = 0
# while i < len(tup):
#   if x == tup[i]:
#     print("FOUND at idx", i)
#     break
#   else:
#     print("Finding...")
#   i += 1

#using for
#Q5. Print the elements of the following list using a loop:
# list1 = [1,4,9,16,25,36,49,64,81,100]
# for i in list1:
#   print(i)

#Q6. Search for a number x in this tuple using for loop:
# tup = (1,4,9,16,25,36,49,64,81,100)
# x = int(input("Emter a number: "))
# idx = 0
# for el in tup:
#   if el == x:
#     print("FOUND at idx", idx)
#     break
#   idx += 1
# else:
#   print("END")

#using for & range()
#Q7. Print numbers from 1 to 100.
# for i in range(1,101):
#   print(i)

#Q8. Print numbers from 100 to 1.
# for i in range(100, 0, -1):
#   print(i)

# list = []
# for i in range(1, 101):
#   list.append(i)
# list.reverse()
# print(list)

#Q9. Print the multiplication table of a number n.
# n = int(input("Enter a number: "))
# for i in range(1, 11):
#   print(n,"*",i,"=",i*n)

#Q10. WAP to find the sum of first n natural numbers. (using while)
sum = 0
i = 1
n = int(input("Enter a number: "))
while i <= n:
  sum+=i
  i+=1
print("Sum = ", sum)

#Q11. WAP to find the factorial of first n natural numbers. (using for)
# fact = 1
# n = int(input("Enter a numner: "))
# for i in range(1,n+1):
#   fact = fact*i
# print("Factorial is = ", fact)