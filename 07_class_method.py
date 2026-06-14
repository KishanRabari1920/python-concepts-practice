# 1 Class Method to Create Instance from String
# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         # print("Student:", self.name, self.age)


#     def greet(self):
#         return f"Hello, my name is {self.name} and I am {self.age} years old."

#     @classmethod
#     def from_string(cls, info_str):
#         name, age = info_str.split(",")
#         return cls(name, int(age))
    
# s1 = Student.from_string("Kishan,20")
# print(s1.greet())

# s2 = Student.from_string("Kiran,21")
# print(s2.greet())


# 2 Class Method as Alternative Constructor

# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def greet(self):
#         return f"Hello, my name is {self.name} and I am {self.age} years old."

#     @classmethod
#     def with_default_age(cls, name):
#         return cls(name, 18) 
    
# s1 = Student.with_default_age("Kishan")
# print(s1.greet())


#3 Class Method to Modify Class-level Attribute
# class Student:
#     school_name = "ABC High School"

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def greet(self):
#         return f"Hello, my name is {self.name}, I am {self.age} years old and I study at {self.school_name}."

#     @classmethod
#     def change_school_name(cls, new_name):
#         cls.school_name = new_name

# s1 = Student("Kishan", 20)
# print(s1.greet())
# Student.change_school_name("XYZ High School")
# s1.change_school_name("XYZ High School")
# print(s1.greet())

# s2 = Student("Kiran", 21)
# print(s2.greet())

#4 Class Method to Get Class Info
# class Student:
#     school_name = "ABC High School"

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def greet(self):
#         return f"Hello, my name is {self.name}, I am {self.age} years old and I study at {self.school_name}."

#     @classmethod
#     def get_school_info(cls):
#         return f"This is {cls.school_name}."
    
# s1 = Student("Kishan", 20)
# print(s1.greet())       
# print(Student.get_school_info())

# s2 = Student("Kiran", 21)
# print(s2.greet())
# print(Student.get_school_info())


#5 Class Method to Count Instances
# class Student:
#     instance_count = 0

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         Student.instance_count += 1

#     def greet(self):
#         return f"Hello, my name is {self.name} and I am {self.age} years old."

#     @classmethod
#     def get_instance_count(cls):
#         return cls.instance_count   
    
# s1 = Student("Kishan", 20)
# print(s1.greet())
# print("Total Students:", Student.get_instance_count())

# s2 = Student("Kiran", 21)
# print(s2.greet())
# print("Total Students:", Student.get_instance_count())


#6 Class Method to Reset Instance Count
# class Student:
#     instance_count = 0

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         Student.instance_count += 1

#     def greet(self):
#         return f"Hello, my name is {self.name} and I am {self.age} years old."

#     @classmethod
#     def get_instance_count(cls):
#         return cls.instance_count   
    
#     @classmethod
#     def reset_instance_count(cls):
#         cls.instance_count = 0

# s1 = Student("Kishan", 20)
# print(s1.greet())
# print("Total Students:", Student.get_instance_count())

# s2 = Student("Kiran", 21)
# print(s2.greet())
# print("Total Students:", Student.get_instance_count())
# Student.reset_instance_count()
# print("Total Students after reset:", Student.get_instance_count())


#7 Class Method to Create Instance from Dictionary
# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def greet(self):
#         return f"Hello, my name is {self.name} and I am {self.age} years old."

#     @classmethod
#     def from_dict(cls, info_dict):
#         print("Creating Student from dict:", info_dict)
#         #Creating Student from dict: {'name': 'Kiran', 'age': 21}

#         return cls(info_dict['name'], info_dict['age'])
    
# s1 = Student.from_dict({'name': 'Kishan', 'age': 20})
# print(s1.greet())
# s2 = Student.from_dict({'name': 'Kiran', 'age': 21})
# print(s2.greet())


#8 Class Method to Display Class Info
# class Student:
#     school_name = "ABC High School"

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def greet(self):
#         return f"Hello, my name is {self.name}, I am {self.age} years old and I study at {self.school_name}."

#     @classmethod
#     def display_class_info(cls):
#         return f"Class Student belongs to {cls.school_name}."
    
# s1 = Student("Kishan", 20)
# print(s1.greet())
# print(Student.display_class_info())

# s2 = Student("Kiran", 21)
# print(s2.greet())   
# print(Student.display_class_info())

