nums = [1,4,9,16,25,36,49,64,81,100]
heroes = ["ironman", "thor", "captain america", "shaktiman"]
cities = ["delhi", "gurgaon", "noida", "pune", "mumbai", "chennai"]

#Q1. WAF to print the length of a list. (list is the parameter)
# def print_length(list): #parameters
#   return len(list)

# print(print_length(nums)) #function call; arguments
# print(print_length(heroes))
# print(print_length(cities))





#Q2. WAF to print the elements of a list in a single line. (list is the parameter)
# def print_elements(list):
#   for i in list:
#     print(i, end=" ")

# print_elements(nums)
# print()
# print_elements(heroes)
# print()
# print_elements(cities)
# print()




#Q3. WAF to find the factorial of n. (n is the parameter)
# def print_fact(n):
#   fact = 1
#   for i in range(1, n+1):
#     fact = fact * i
#   return fact

# print(print_fact(int(input("Enter a number: "))))




#Q4. WAF to convert USD to INR.
# def usd_to_inr(usd):
#   return usd*92.35
# usd = float(input("Enter amount:"))
# print(usd_to_inr(usd), "Indian Rupee")


#Q5. Write a recursive function to calculate the sum of first n natural numbers.
# def print_sum(n):
#   if n == 0:
#     return 0
#   return print_sum(n-1) + n
# n = int(input("Enter a number: "))
# print(print_sum(n))


#Q6. Write a recursive function to print all elements in a list. Hint: use list & index as parameters.
def print_list(list, idx=0):
  if idx == len(list):
    return
  print(list[idx])
  print_list(list,idx+1)


print_list(heroes)