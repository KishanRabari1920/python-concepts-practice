#1
# print((lambda x: x**2)(5))

#2
# l = [1, 2, 3, 4, 5]
# squared = list(map(lambda x: x**2, l))
# print(squared)

#3
# l = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# even = list(filter(lambda x: x % 2 == 0, l))
# print(even)

#4
# num = int(input("Enter a number: "))
# result = (lambda x: "Even" if x % 2 == 0 else "Odd")(num)
# print(result)

#5
students_list = [
    {"name": "Raman", "marks": 78},
    {"name": "Radha", "marks": 35},
    {"name": "Nitin", "marks": 90},
    {"name": "Pooja", "marks": 28},
    {"name": "Kajal", "marks": 45}
    ]
result_status = list(map(lambda student: {student["name"]: "Pass" if student["marks"] >= 40 else "Fail"}, students_list))

print(result_status)