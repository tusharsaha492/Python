# f = open("demo.txt", "r")

# data = f.read()
# data = f.read(5)
# print(data)
# print(type(data))

# line1 = f.readline()
# print(line1)
# line2 = f.readline()
# print(line2)
# line3 = f.readline()
# print(line3)


# f.close()


# ----------------------------------------------------------------------------------------------------------------------
# f = open("demo.txt", "w")

# f.write("I want to learn JavaScript tomorrow.")

# f.close()

# ----------------------------------------------------------------------------------------------------------------------
# f = open("demo.txt", "a")

# f.write("\nAfter that nodejs.")

# f.close()

# ----------------------------------------------------------------------------------------------------------------------
# f = open("sample.txt", "w") # creates the non existent file automatically
# f.close()
# ----------------------------------------------------------------------------------------------------------------------
# f = open("sample.txt", "a")
# f.close()

# ----------------------------------------------------------------------------------------------------------------------
# f = open("demo.txt", "r+") # no truncate; read + overwrite; ptr at the start
# f.write("abc")
# print(f.read())
# f.close()

# ----------------------------------------------------------------------------------------------------------------------
# f = open("demo.txt", "w+") # truncate; read + overwrite
# print(f.read())
# f.write("abc")
# f.close()

# ----------------------------------------------------------------------------------------------------------------------
# f = open("demo.txt", "a+") # no truncate; read + append; ptr at the end
# print(f.read())
# f.write("abc")
# f.close()

# ----------------------------------------------------------------------------------------------------------------------
# with open("demo.txt", "r") as f:
#   data = f.read()
#   print(data)

# with open("demo.txt", "w") as f:
#   f.write("new data")

# ----------------------------------------------------------------------------------------------------------------------
import os
os.remove("sample.txt")