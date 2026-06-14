# Dictionary Comprehension Example
# students_marks = {
#     "Raman": 78,
#     "Radha": 35,
#     "Nitin": 90,
#     "Pooja": 28,
#     "Kajal": 45
# }

# result = {
#     name: "Pass" if marks >= 40 else "Fail"
#     for name, marks in students_marks.items()
# }

# print(result)


#2
original = {"A": 1, "B": 2, "C": 1, "D": 2}

result = {v : [k for k, val in original.items() if val == v] for v in set(original.values())}

print(result)
print(type(result))
print(result[1][0])#A
print(result[2][1])#D