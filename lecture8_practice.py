#Q. Create student class that takes name & marks of 3 subjects as arguments in constructor. Then create a method to print the average.
# class Student:

#   def __init__(self, name, phy, chem, maths):
#     self.name = name
#     self.phy = phy
#     self.chem = chem
#     self.maths = maths

#   def cal_avg(self):
#     total_marks = self.maths + self.chem + self.phy
#     return total_marks/3
  
# s1 = Student("Karan", 97, 95, 98)
# print(s1.cal_avg())



# 2nd method
# class Student:
#   def __init__(self, name, marks):
#     self.name = name
#     self.marks = marks
  
#   def cal_avg(self):
#     total_marks = 0
#     for i in self.marks:
#       total_marks += i
#     return total_marks/3
  
# s1 = Student("Arjun", [97,95,98])
# print(s1.cal_avg())


# ---------------------------------------------------------------------------------------------------------------------------------

#Q. Create Account class with 2 attributes - balance & account no. Create methods for debit, credit & printing the balance.
# class Account:
#   def __init__(self, acc, bal):
#     self.acc = acc
#     self.bal = bal
  
#   def debit(self, amt):
#     self.bal = self.bal - amt

#   def credit(self, amt):
#     self.bal = self.bal + amt
  
#   def get_bal(self):
#     return self.bal
  

# p1 = Account(12345, 1000)
# p1.debit(100)
# p1.credit(10000)
# print(p1.get_bal())

# ---------------------------------------------------------------------------------------------------------------------------------

#Q. Define a Circle class to create a circle with radius r using the constructor. Define an Area() method of the class which calculates the area of the circle. Define a parameter() method of the class which allows you to calculate the perimeter of the circle.

# class Circle:
#   def __init__(self, radius):
#     self.radius = radius

#   def area(self):
#     return (22/7) * self.radius * self.radius
  
#   def perimeter(self):
#     return 2 * (22/7) * self.radius
  
# c1 = Circle(4)
# print("area of circle =",c1.area())
# print("perimeter of circle =",c1.perimeter())





# ---------------------------------------------------------------------------------------------------------------------------------
#Q. Define a Employee class with attributes role, department & salary. This class also has a showDetails() method. Create an Engineer class that inherits properties from Employee & has additional attributes: name & age.

# class Employee:
#   def __init__(self, role, dept, salary):
#     self.role = role
#     self.dept = dept
#     self.salary = salary

#   def showDetails(self):
#     print("role:",self.role,", Dept:",self.dept,", Salary:",self.salary)

# class Engineer(Employee):
#   def __init__(self, name, age):
#     self.name = name
#     self.age = age
#     super().__init__("Engineer", "IT", "75,000")

# e1 = Engineer("Elon Musk",40)
# e1.showDetails()

# -----------------------------------------------------------------------------------------------------------------------------------
#Q. Create a class called Order which stores item & its price. Use Dunder function __gt__() to convey that: order1 > order2 if price of order1 > price of order2

class Order:
  def __init__(self, item, price):
    self.item = item
    self.price = price

  def __gt__(self, odr2):
    return self.price > odr2.price

odr1 = Order("Tooth brush", 60)
odr2 = Order("cold drink 2l", 95)
    
print(odr1 > odr2)