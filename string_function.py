str = "i am studying Python programming language."
print(str.replace("Python", "Java"))
print(str)
print(str.capitalize())
print(str) #capitalize() does not change the original string, it returns a new string with the first character capitalized and the rest of the characters in lowercase.

str = str.capitalize()
print(str) #Now the original string is changed because we have assigned the new string returned by capitalize() to the variable str.

print(str.title())
print(str.upper())
print(str.lower())
# print(str.swapcase())

print(str.replace("o", "a"))
print(str.find("o"))
print(str.find("Q")) #find() returns the index of the first occurrence of the specified substring. If the substring is not found, it returns -1.
print(str.count("o"))