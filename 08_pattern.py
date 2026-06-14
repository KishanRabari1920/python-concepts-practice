# # pyramid with spaces
# def pyramid_with_spaces(n):
#     for i in range(n):
#         for j in range(n - i - 1):
#             print(" ", end="")
#         for k in range(2 * i + 1):
#             print("*", end="")
#         print()  

# pyramid_with_spaces(3)  

# def pyramid_with_spaces(rows,cols):
#     for i in range(rows):
#         for j in range(cols):
#             # condition: star positions depend on row and column
#             if (i + j) % 2 == 0 and j >= rows - i - 1 and j <= rows + i - 1:
#                 print("1", end="")
#             else:
#                 print("0", end="")
#         print()

# pyramid_with_spaces(4,5) 


n=6
for i in range(n):
    print(" "*(n-i)," *"*i)
for i in range(n,0,-1):
    print(" "*(n-i)," *"*i)
    






      