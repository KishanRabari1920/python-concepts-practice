# 1 space complexity and time complexity is more
# because making list,taking 3 variables,3 operation from memory ,then returning value
# def sec_greatest(a,b,c):
    
#     l1 = [a,b,c]
#     l1.remove(max(l1))
#     return max(l1)

# print(sec_greatest(10,20,30))


#1 do if by if else
# def sec_greatest(a,b,c):

#     if (a>b and a<c) or (a>c and a<b) :
#         print(f"second greatest {a}")
#     elif (b>c and b<a) or (b>a and b<c) :
#         print(f"second greatest {b}")
#     elif (c>a and c<b) or (c>b and c<a) :
#         print(f"second greatest {c}")

# sec_greatest(20,12,23)


#1 if-else and for loop - time complexity (O)n space complexity (O)n - list based for record and also 2nd largest
# def second_greatest(nums):
#     if len(nums) < 2:
#         return None  # second greatest not possible
    
#     first = second = float('-inf')  # initialize
    
#     for num in nums:
#         if num > first:
#             # update both
#             second = first
#             first = num
#         elif num > second and num != first:
#             # update only second
#             second = num
    
#     return second if second != float('-inf') else None

# print(second_greatest([20, 12, 23]))       
# print(second_greatest([5, 1, 9, 7, 9]))    
# print(second_greatest([10]))  

#-inf ek aise value hai to kisi bhi finite number phir chahe vo negative ho ya positive usse choti hi hogi
#eg :- x = float(-inf) -> x < -10000 -> True
# inf ek aise value hai to kisi bhi finite number phir chahe vo negative ho ya positive usse badi hi hogi
#eg :- x = float(-inf) -> x < -10000 -> False



#1 if-else for-loop time-complexity (O)n space-complexity (O)1 - stream-based for big-data analysis or operation
# no data-record /remembering.
# def second_greatest_stream(n):
#     first = second = float('-inf')
#     for _ in range(n):
#         num = int(input("Enter number: "))
#         if num > first:
#             second = first
#             first = num
#         elif num > second and num != first:
#             second = num
#     return second if second != float('-inf') else None

# print(second_greatest_stream(5))



#2 factorial - time complexity is (more) (O)n  space complexity (O)1
# def fact(n):
#     mul=1
#     for i in range(1,n+1):
#         mul*=i
#     print(f"factorial is {n} : {mul}")
    
# fact(5)

#2 factorial - recursion -> time complexity is (O)n space complexity (O)n
# def fact(n):
#     if n==1:
#         return 1
#     return n * fact(n-1)

# print("factorial is : ",fact(5))           


 