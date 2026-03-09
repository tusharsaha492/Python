# collection = {1,2,3,4}
# print(collection)
# print(type(collection))

# collection = {1,2,2,2,"hello","world","world",4}
# print(collection)
# print(len(collection)) # total number of items

#empty set syntax
collection = set()
print(type(collection))



# Set Methods
# Sets -> mutable
# Set -> elements -> immutable

collection.add(1)
collection.add(2)
collection.add(2)
collection.add("apnacollege")
collection.add((1,2,3))
# collection.add([1,2,3]) # Error

# collection.remove(1)
# collection.remove(7) # Error

# collection.clear()
print(collection)
print(len(collection))

# -----------------------------------------------------------------------------
collection1 = {"apnacollege", "hello", "world", "coding", "python"}
print(collection1.pop())
print(collection1.pop())

# -----------------------------------------------------------------------------
set1 = {1,2,3}
set2 = {3,4,5}
print(set1.union(set2))
print(set1.intersection(set2))
print(set1)
print(set2)