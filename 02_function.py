#1
# def greet(name):
#     print(f"Hello, {name}!")
# greet("Manish")


#2
# def square(n):
#     return n * n

# n = int(input("Enter a number to square: "))
# print(f"Square of {n} is {square(n)}")

#3
# def country(name,country="India"):
#     print(f"{name} is from {country}")

# country("Kishan")
# country("Joshua","Africa")


#4
# def check_number(num):
#     if num > 0:
#         return "Positive"
#     elif num < 0:
#         return "Negative"
#     else:
#         return "Zero"

# number = float(input("Enter a number:"))
# print(f"The number : {number} is {check_number(number)}")


#5
# def sum_list(numbers_list):
#     sum = 0
#     for num in numbers_list:
#         sum += num
#     return sum

# size = int(input("Enter the size of the list: "))
# num_list = []

# for i in range(size):
#     num_list.append(float(input(f"Enter element {i+1}: ")))
# print(f"Sum of the list is: {sum_list(num_list)}")


#6
# def print_even(numbers_list):
#     for num in numbers_list:
#         if num % 2 == 0:
#             print(num)

# size = int(input("Enter the size of the list: "))

# num_list = []

# for i in range(size):
#     num_list.append(int(input(f"Enter element {i+1}: ")))

# print("Even numbers in the list are:")
# print_even(num_list)


#7
# def count_elements(tuple_data):
#     return len(tuple_data)

# def replace_None_Value(tuple_data,replaced_value):
#     return tuple(replaced_value if i is None else i for i in tuple_data)

# t1 = (1, 2, 3, 4, 5,None,"Kishan",True,None)

# print(f"Number of elements in the tuple: {count_elements(t1)}")
# print(f"Tuple after replacing None values: {replace_None_Value(t1,0)}")


#8
# def unique_elements(lst):
#     return set(lst)

# size = int(input("Enter the size of the list: "))
# num_list = []
# for i in range(size):
#     num_list.append(input(f"Enter element {i+1}: "))
# print(f"Unique elements in the list: {unique_elements(num_list)}")


#9
# def get_price(products_dict,item):
#     if(item in products_dict):
#         return products_dict[item]
#     else:
#         return "Item not found"

# fruit_products = {
#     "apple": 100,
#     "banana": 40,
#     "orange": 80
# }

# item = input("Enter the fruit name to get its price: ").lower()

# print(f"The price of {item} is: {get_price(fruit_products,item)}")


#10
# def grade(marks):
#     if marks >= 90:
#         return "A"
#     elif marks >= 80:
#         return "B"
#     elif marks >= 70:
#         return "C"
#     elif marks >= 60:
#         return "D"
#     else:
#         return "F"

# def result(grade):
#     if grade == "A" or grade == "B" or grade == "C" or grade == "D":
#         return "Passed"
#     else:
#         return "Failed"
    
# stud_marks = float(input("Enter the student's marks: "))

# grade = grade(stud_marks)

# print(f"The grade for the marks {stud_marks} is: {grade}")
# print(f"The student has {result(grade)}.")


#11

# def is_leap(year):
    
#     if year>=1900 and year<=(10**5):
#         if year%100 == 0:
#             return False
#         elif year%400 == 0:
#             return True
#         elif year%4 == 0:
#             return True
#         else:
#             return False

# year = int(input())
# print(is_leap(year))

#12
# def is_leap(year):
#     if year % 400 == 0:
#         return True
#     elif year % 100 == 0:
#         return False
#     elif year % 4 == 0:
#         return True
#     else:
#         return False

# year = int(input())
# print(is_leap(year))

#m1 num in decimal, octal, hexadecimal, binary    
# def format_num(n):
#     for i in range(n+1):
#         print(f"{format(i,"n")}\t{format(i,"o")}\t{format(i,"X")}\t{format(i,"b")}")

# n = int(input().strip())
# format_num(n)

# #m1 method-2 
# def print_formatted(number):
#     width = len(bin(number)) - 2  
#     for i in range(1, number + 1):
#         print(str(i).rjust(width),
#             format(i, "o").rjust(width),
#             format(i, "X").rjust(width),
#             format(i, "b").rjust(width))

# n = int(input())
# print_formatted(n)