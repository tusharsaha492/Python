# tup = (2,1,3,1)
# print(tup[1:3]) # Slicing of tuple is same as slicing of strings and slicing of lists
# print(type(tup))
# print(tup[0])
# tup[0] = 5 #TypeError: 'tuple' object does not support item assignment

# tup = () #valid empty tuple
# print(tup)
# print(type(tup))

# tup = (1,)
# print(tup)
# print(type(tup))

# tup = (1) #Python consider it as an Integer
# print(tup)
# print(type(tup))

# tup = (1.0) #Python will consider it as Floating type

# tup = ("hello") #Python will consider it as String
# print(type(tup))


# tup = ("hello",)
# print(type(tup))


tup = (1,2,3,4,6,7,2,3,2)
print(tup.index(2)) 
print(tup.count(2))