#marks = [] # declaration of an empty list
# marks = [12.5,45.5,76.3,56.7,65.6]
# print(marks)
# print(type(marks))
# print(marks[0])
# print(marks[1])
# print(len(marks))

student = ["Karan", 95.4, 17, "Delhi"]
print(student)
print(student[0])
student[0] = "Arjun"
print(student)
# print(student[5]) #IndexError: list index out of range

marks = [85,94,76,63,48]
print(marks[1:4])
print(marks[1:])
print(marks[:4])
print(marks[-3:-1])


list = [2,1,3]
list.append(4)
print(list)
list.sort()
print(list)
# print(list.sort()) # returns None
list.sort(reverse=True)
print(list)

list2 = ["banana", "litchi", "apple"]
list2.sort()
print(list2)

list3 = ['a', 'd', 'e', 'f', 'c', 'b']
list3.reverse()
print(list3)


list4 = [2,1,3]
list4.insert(1,5)
print(list4)


list5 = [2,1,3,1]
list5.pop(2)
print(list5)
list5.remove(1)
print(list5)