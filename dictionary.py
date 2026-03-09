info = {
  "name" : "Apna College",
  "age" : 23,
  "address" : "Delhi",
  "is_adult" : True,
  "CGPA" : 9.7,
  "subjects" : ["Python", "Java", "C", "JavaScript"],
  "topics" : ("dictionary", "set")
}

# print(info)
# print(type(info))
# print(info["name"])
# print(info["surname"]) # Error
# print(info["address"])
# print(info["topics"])


info["name"] = "Tushar" #overwrite
print(info["name"])
info["surname"] = "Saha"
print(info)


# null/empty dictionary syntax
null_dict = {}
print(null_dict)
print(type(null_dict))

null_dict["name"] = "ApnaCollege"
print(null_dict)