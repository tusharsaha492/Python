#Q1. WAP to ask user to enter names of their 3 favorite movies & store them in a list.
# movies = []
# mov1 = input("Enter first favorite movie:")
# mov2 = input("Enter second favorite movie:")
# mov3 = input("Enter third favorite movie:")
# movies.append(mov1)
# movies.append(mov2)
# movies.append(mov3)
# print(movies)


# -----------------------------------------------------------------------------------------------------------------------
#Q2. WAP to check if a list contains a palindrome of elements. (Hint: use copy() method) [1,2,3,2,1] [1,"abc","abc",1]
list1 = [1,2,3,2,1]
list2 = [1,2,3]

# copy_list1 = list1.copy()
# copy_list1.reverse()
# if list1 == copy_list1:
#   print("Palindrome")
# else:
#   print("Not Palindrome")

# copy_list2 = list2.copy()
# copy_list2.reverse()
# if list2 == copy_list2:
#   print("Palindrome")
# else:
#   print("Not Palindrome")

# -----------------------------------------------------------------------------------------------------------------------
#Q3. WAP to count the number of students with the "A" grade in the following tuple. ["C","D","A","A","B","B","A"]
grades = ("C","D","A","A","B","B","A")
print(grades.count("A"))

# -----------------------------------------------------------------------------------------------------------------------
#Q4. Store the above values in a list & sort them from "A" to "D".
# grades = ["C","D","A","A","B","B","A"]
# grades.sort()
# print(grades)