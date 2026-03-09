#Q1. Store following word meanings in a python dictionary:
# table : "a piece of furniture", "list of facts & figures"
# cat : "a small animal"

# dictionary = {
#   "cat" : "a small animal",
#   "table" : ["a piece of furniture", "list of facts and figures"]
# }
# print(dictionary)


# --------------------------------------------------------------------------------------------------------------------------
#Q2. You are given a list of subjects for students. Assume one classroom is required for 1 subject. How many classrooms are needed by all students.
# "python", "java", "C++", "python", "javascript", "java", "python", "java", "C++", "C"

# subjects = {"python", "java", "C++", "python", "javascript", "java", "python", "java", "C++", "C"}
# print(subjects)
# print(len(subjects))

# --------------------------------------------------------------------------------------------------------------------------
#Q3. WAP to enter marks of 3 subjects from the user and store them in a dictionary. Start with an empty dictionary & add one by one. Use subject name as key & marks as value.
# marks = {}
# marks.update({"chem": int(input("Enter marks of chemistry: "))})
# marks.update({"phy":int(input("Enter marks of physics: "))})
# marks.update({"maths":int(input("Enter marks of maths: "))})
# print(marks)

# --------------------------------------------------------------------------------------------------------------------------
#Q4. Figure out a way to store 9 & 9.0 as separate values in the set. (You can take help of built-in data types)
# values = {9,9.0} #set
# values1 = (9,9.0) #tuple
# print(values)
# print(values1)

values = {9,"9.0"}
print(values)
values = {"9", 9.0}
print(values)

values = {("float",9.0), ("int",9)}
print(values)

# collection = set()
# collection.add(9)
# collection.add("9.0")
# print(collection)
