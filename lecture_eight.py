# class Student:
#   name = "Karan"
#   def __init__(self):
#     print(self)
#     print("Adding new student in database")
  

# s1 = Student() # object or instance of class
# print(s1)
# print(s1.name)

# s2 = Student()
# print(s2.name)

# ----------------------------------------------------------------------------------------------------------------------

# class Car:
#   brand = "mercedes"
#   color = "blue"

# c1 = Car()
# print(c1.brand)
# print(c1.color)

# ----------------------------------------------------------------------------------------------------------------------


# class Student:
#   def __init__(self, fullname):
#     self.name = fullname
#     print("Adding new student in database")
  

# s1 = Student("Karan")
# print(s1.name)
# s2 = Student("Arjun")
# print(s2.name)

# ----------------------------------------------------------------------------------------------------------------------



# class Student:

#   def __init__(self, name, marks):
#     self.name = name
#     self.marks = marks
#     print("Adding new student in database")
  

# s1 = Student("Karan", 97)
# print(s1.name, s1.marks)
# s2 = Student("Arjun", 98)
# print(s2.name, s2.marks)

# ----------------------------------------------------------------------------------------------------------------------

# class Student:

#   # default constructors
#   def __init__(self):
#     pass

#   #parameterized constructors
#   def __init__(self, name, marks):
#     self.name = name
#     self.marks = marks
#     print("Adding new student in database")
  

# s1 = Student("Karan", 97)
# print(s1.name, s1.marks)
# s2 = Student("Arjun", 98)
# print(s2.name, s2.marks)


# ----------------------------------------------------------------------------------------------------------------------

# class Student:
#   college_name = "ABC College" # class attribute; common for all instance

#   def __init__(self, name, marks):
#     self.name = name # instance attribute; different for different instance
#     self.marks = marks
#     print("Adding new student in database")
  

# s1 = Student("Karan", 97)
# print(s1.name, s1.marks)
# s2 = Student("Arjun", 98)
# print(s2.name, s2.marks)

# print(s2.college_name)
# print(Student.college_name)

# ----------------------------------------------------------------------------------------------------------------------

# class Student:
#   college_name = "ABC College"
#   name = "anonymous"

#   def __init__(self, name, marks):
#     self.name = name #object/instance attr > class attr
#     self.marks = marks
#     print("Adding new student in database")
  

# s1 = Student("Karan", 97)
# print(s1.name)

# ----------------------------------------------------------------------------------------------------------------------

# class Student:
#   college_name = "ABC College"

#   def __init__(self, name, marks):
#     self.name = name
#     self.marks = marks
  
#   def welcome(self):
#     print("Welcome student,", self.name)

#   def get_marks(self):
#     return self.marks
  
# s1 = Student("Karan", 97)
# s1.welcome()
# print("Your marks:", s1.get_marks())

# ----------------------------------------------------------------------------------------------------------------------

# topic - static methods

# class Student:
#   college_name = "ABC College"

#   def __init__(self, name, marks):
#     self.name = name
#     self.marks = marks

#   @staticmethod # decorator
#   def hello():
#     print("hello")
  
#   def welcome(self):
#     print("Welcome student,", self.name)

#   def get_marks(self):
#     return self.marks
  
# s1 = Student("Karan", 97)
# s1.hello()
# s1.welcome()
# print("Your marks:", s1.get_marks())


# Decorators allow us to wrap another function in order to extend the behavior of the wrapped function, without permanently modifying it

# ----------------------------------------------------------------------------------------------------------------------------------------

#Abstraction & Encapsulation
# class Car:
#   def __init__(self):
#     self.acc = False
#     self.brk = False
#     self.clutch = False
  
#   def start(self):
#     self.acc = True
#     self.clutch = True
#     print("Car started")

# s1 = Car()
# s1.start()

# ----------------------------------------------------------------------------------------------------------------------------------------

# del Keyword
# class Student:
#   def __init__(self, name):
#     self.name = name

# s1 = Student("Tushar")
# print(s1)
# del s1
# print(s1)

# print(s1.name)
# del s1.name
# print(s1.name)

# ----------------------------------------------------------------------------------------------------------------------------------------

# private attribute
# class Account:
#   def __init__(self, acc_no, acc_pass):
#     self.acc_no = acc_no
#     self.__acc_pass = acc_pass

#   def reset_pass(self):
#     print(self.__acc_pass)

# acc1 = Account("12345", "wghrwdcsdc")
# print(acc1.acc_no)
# acc1.reset_pass()

# print(acc1.__acc_pass) # error

# ----------------------------------------------------------------------------------------------------------------------------------------

# class Person:
#   __name = "anonymous"

#   def __hello(self):
#     print("hello person!")

#   def welcome(self):
#     self.__hello()

# p1 = Person()
# print(p1.__name)
# p1.__hello()

# p1.welcome()

# ----------------------------------------------------------------------------------------------------------------------------------------

#Inheritance
# class Car:
#   color = "black"
#   @staticmethod
#   def start():
#     print("Car started..")

#   @staticmethod
#   def stop():
#     print("Car stopped..")

# class ToyotaCar(Car):
#   def __init__(self, name):
#     self.name = name

# car1 = ToyotaCar("Fortuner")
# car2 = ToyotaCar("Supra")

# print(car1.name)
# print(car1.color)
# car1.start()

# ----------------------------------------------------------------------------------------------------------------------------------------
#multi level inheritance
# class Car:
#   @staticmethod
#   def start():
#     print("Car started..")

#   @staticmethod
#   def stop():
#     print("Car stopped..")

# class ToyotaCar(Car):
#   def __init__(self, brand):
#     self.brand = brand

# class Fortuner(ToyotaCar):
#   def __init__(self, type):
#     self.type = type

# car1 = Fortuner("diesel")
# car1.start()

# ----------------------------------------------------------------------------------------------------------------------------------------
#multiple inheritance
# class A:
#   varA = "welcome to class A"

# class B:
#   varB = "welcome to class B"

# class C(A, B):
#   varC = "welcome to class C"

# c1 = C()

# print(c1.varC)
# print(c1.varB)
# print(c1.varA)

# ----------------------------------------------------------------------------------------------------------------------------------------
#super method

# class Car:
#   def __init__(self, type):
#     self.type = type

#   @staticmethod
#   def start():
#     print("Car started..")

#   @staticmethod
#   def stop():
#     print("Car stopped..")

# class ToyotaCar(Car):
#   def __init__(self, name, type):
#     super().__init__(type)
#     self.name = name
#     super().start()

# car1 = ToyotaCar("prius", "electric")
# print(car1.type)

# ----------------------------------------------------------------------------------------------------------------------------------------

# class method

# class Person:
#   name = "anonymous"

#   def changeName(self, name):
#     self.name = name

# p1 = Person()
# p1.changeName("Rahul Kumar")
# print(p1.name)
# print(Person.name)

# ----------------------------------------------------------------------------------------------------------------------------------------

# class Person:
#   name = "anonymous"

#   def changeName(self, name):
#     # Person.name = name
#     self.__class__.name = name

# p1 = Person()
# p1.changeName("Rahul Kumar")
# print(p1.name)
# print(Person.name)

# ----------------------------------------------------------------------------------------------------------------------------------------

# class Person:
#   name = "anonymous"

#   @classmethod
#   def changeName(cls, name):
#     cls.name = name

# p1 = Person()
# p1.changeName("Rahul Kumar")
# print(p1.name)
# print(Person.name)

# ----------------------------------------------------------------------------------------------------------------------------------------

# @property decorator

# class Student:
#   def __init__(self, phy, chem, maths):
#     self.phy = phy
#     self.chem = chem
#     self.maths = maths

#   @property
#   def percentage(self):
#     return str((self.chem+self.maths+self.phy)/3) + "%"
  
# stu1 = Student(98, 97, 99)
# print(stu1.percentage)

# stu1.phy = 86
# print(stu1.percentage)

# ----------------------------------------------------------------------------------------------------------------------------------------

#polymorphism

#Implicit
# print(1 + 2) #3
# print("apna" + "college") #concatenate
# print([1,2,3] + [4,5,6]) #merge

# ----------------------------------------------------------------------------------------------------------------------------------------
# class Complex:
#   def __init__(self, real, img):
#     self.real = real
#     self.img = img

#   def showNumber(self):
#     print(self.real,"i +", self.img,"j")

#   def add(self, num2):
#     newReal = self.real + num2.real
#     newImg = self.img + num2.img
#     return Complex(newReal, newImg)

# num1 = Complex(1,3)
# num1.showNumber()

# num2 = Complex(4,6)
# num2.showNumber()

# num3 = num1.add(num2)
# num3.showNumber()

# ----------------------------------------------------------------------------------------------------------------------------------------

class Complex:
  def __init__(self, real, img):
    self.real = real
    self.img = img

  def showNumber(self):
    print(self.real,"i +", self.img,"j")

  def __add__(self, num2):
    newReal = self.real + num2.real
    newImg = self.img + num2.img
    return Complex(newReal, newImg)
  
  def __sub__(self, num2):
    newReal = self.real - num2.real
    newImg = self.img - num2.img
    return Complex(newReal, newImg)

num1 = Complex(1,3)
num1.showNumber()

num2 = Complex(4,6)
num2.showNumber()

num3 = num1 - num2
num3.showNumber()