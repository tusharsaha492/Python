student = {
  "name" : "Rahul Kumar",
  "subjects" : {
    "phy" : 97,
    "chem" : 98,
    "maths" : 96
  }
}

# print(student)
# print(student["subjects"])
# print(student["subjects"]["phy"])
# print(student["subjects"]["chem"])


# dictionary methods
print(student.keys())
print(list(student.keys())) # type casting into list

print(len(student))
print(len(list(student.keys())))


print(student.values())
print(list(student.values()))

print(student.items())
print(list(student.items()))

print(student["name"])
print(student.get("name"))

# print(student["name2"]) #error
print(student.get("name2")) # No error -> None


# student.update({"city": "Delhi"})
new_dict = {"city": "Delhi", "age":16}
# new_dict = {"name": "Neha Kumari", "age":16}
student.update(new_dict)
print(student)