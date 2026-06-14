#1 default Constructor
# class Student:
#     def __init__(self):
#         print("Student Object Created")

# s1 = Student()


#2 Parameterized Constructor
# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def greet(self):
#         return f"Hello, my name is {self.name} and I am {self.age} years old."

# s1 = Student("Kishan", 20)
# print(s1.greet())    


#3 Multiple Objects
# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def greet(self):
#         return f"Hello, my name is {self.name} and I am {self.age} years old."
    
# s1 = Student("Kishan", 20)
# s2 = Student("Alice", 22)
# print(s1.greet())
# print(s2.greet())

#3 default Parameter Values
# class Student:
#     def __init__(self, name="Unknown", age=0):
#         self.name = name
#         self.age = age

#     def greet(self):
#         return f"Hello, my name is {self.name} and I am {self.age} years old."

# s1 = Student()
# s2 = Student("Kishan")
# s3 = Student("Alice", 22)
# s4 = Student(age=25)

# print(s1.greet())
# print(s2.greet())
# print(s3.greet())
# print(s4.greet())

#4 Object Attributes Modification
# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def greet(self):
#         return f"Hello, my name is {self.name} and I am {self.age} years old."

# s1 = Student("Kishan", 20)
# print(s1.greet())
# s1.name = "Kiran"
# s1.age = 21
# print(s1.greet())

#5 Method to Update Attributes
# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def greet(self):
#         return f"Hello, my name is {self.name} and I am {self.age} years old."

#     def update_info(self, name, age):
#         self.name = name
#         self.age = age

# s1 = Student("Kishan", 20)
# print(s1.greet())
# s1.update_info("Kiran", 21)
# print(s1.greet())


#6 Method with Default Parameters
# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def greet(self, greeting="Hello"):
#         return f"{greeting}, my name is {self.name} and I am {self.age} years old."
    
# s1 = Student("Kishan", 20)
# print(s1.greet())
# print(s1.greet("Hi"))


#7 Method to Display Attributes
# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def greet(self, greeting="Hello"):
#         return f"{greeting}, my name is {self.name} and I am {self.age} years old."

#     def display_info(self):
#         return f"Name: {self.name}, Age: {self.age}"    
    
# s1 = Student("Kishan", 20)
# print(s1.greet())
# print(s1.display_info())
# print(s1.greet("Hi"))