# 1.
# for i in range(1,5):
#     for j in range(1,i+1):
#         print(j,end="")
#     print()

# 2.
# for i in range(1,5):
#     ch='a'
#     for j in range(i):
#         print(ch,end="")
#         ch = chr(ord(ch)+1) #ord convert charater into ascii then chr convert ascii in character with incremented value
#     print()

# 1.
# a =[10,20,"30",40,50,"60"]
# mul=1
# for i in range(len(a)):
#     a[i] = int(a[i])
#     mul*=a[i]
# print(mul)

#2
# num = int(input("Enter The Number : "))
# fact=1
# for i in range(num,0,-1):
#     fact*=i
# print(f"Factorial of {num} : {fact}")    

#3
# size = int(input("Enter The Size Of List: "))
# l=[]
# for i in range(size):
#     element = input("Enter the Element to append : ")
#     if(element != ""):
#         l.append(element)
#     else:
#         print("Don't give empty element ! Please Enter Again :")
#         element = input("Enter the Element to append : ")
#         l.append(element)
# print(f"List : {l}")
        
    
#4
# n = int(input())
# for i in range(1,21):
#     if i < n:
#         print(i**2)     

#5 with spaces
# n = int(input())
# l = list()
# for i in range(1,n+1):
#     l.append(i)
# print(l)

#6 without spaces
# n = int(input())
# for i in range(1,n+1):
#     print(i,end="") 


n = 5

for i in range(n, -n, -1):

    # spaces
    for s in range(abs(i)):
        print("    ", end="")

    # numbers
    for num in range(n, 0, -1):
        if num >= abs(i) + 1:
            print(num, end="   ")

    for num in range(1, n + 1):
        if num > abs(i) + 1:
            print(num, end="   ")

    print()
    print()