# # a = {1,22,3,4,5}
# # # print(a.add(6))
# # added_element = a.add(6)
# # print(added_element)
# # print(a)

# # a.update([7,8,5])
# # print(a)


# #number guessing game

# import random

# def number_guessing_game():
#     secret_number = random.randint(1, 100)
#     attempts = 0
#     max_attempts = 10

#     print("Welcome to the Number Guessing Game!")
#     print("I'm thinking of a number between 1 and 100.")

#     while attempts < max_attempts:
#         try:
#             guess = int(input("Enter your guess: "))
#             attempts += 1

#             if guess < secret_number:
#                 print("Too low! Try again.")
#             elif guess > secret_number:
#                 print("Too high! Try again.")
#             else:
#                 print(f"Congratulations! You guessed the number in {attempts} attempts.")
#                 break
#         except ValueError:
#             print("Please enter a valid number.")

#     if attempts == max_attempts and guess != secret_number:
#         print(f"Sorry, you've run out of attempts. The number was {secret_number}.")

# number_guessing_game()

# l = [x if x>2 else None for x in range(5) if x%2==0]
# print(l)
# s ={1,22,3,4,22,5,7}
# s = {x for x in range(1,11)}
# print(s)

# dictionary comprehension

# d = {x:y**2 for x in range(1,11) for y in range(1,11)}
# print(d)
# dic = {
#     "a":10,
#     "b":20
# }

# d = {x:dic[x]+10  for x in dic }
# print(d)

# arg =1,2,3,4,5,6
# def sum_num(*args):
#     sum=0
#     print(type(args))
#     for i in args:
#         sum+=i
#     print(sum)

# sum_num(1,2,3,4,5)


# first,*middle,least = [1,2,3,4,5,6,7,8]
# print(first)
# print(middle)
# print(least)


# print(type(middle))


# a=[1,2,3,4,5]
# b=['a','b','c','d','e']

# for i,j in zip(a,b):
#     print(i,j)

# a = [1,2,3,4]
# b = list(zip(a))

# print(b)
# print("-->", type(b[0]))
# print(b[0])
# print(b[0][0])
# print(b[0][1])


# pairs = [{i: j} for i in [1, 2, 3] for j in [4, 5]]
# print(pairs)
# print(pairs[0].keys())
# print(pairs[3].values())
 


# frequency to character in word. time complexity O(n^2) space O(n)
# s = "Programmer"
# d = dict()
# for ch in s:
#     if ch in d:
#         d[ch] += 1
#     else:
#         d[ch] = 1

# print(d)

#optimized way with less time complexity O(n) space O(n)
# s = "Programmer"
# d = dict()
# for ch in s:
#     d[ch] = d.get(ch, 0) + 1
# print(d)


# frequency of words in list time complexity O(n) space O(n)
# l = ["Hello","Hi","Hello","Hi","Hi","Hi","Good Morning"]
# d = dict()
# for word in l:
#     d[word] = d.get(word,0) +1
# print(d)    


# frequency of words in sentence time complexity O(n) space O(n)

s = "hello How are you ? how are you doing ?"
l = s.lower().split(" ")
print(l)
d = dict()
for word in l:
    d[word] = d.get(word,0) +1
print(d) 

# optimized using comprehension time complexity O(n) space O(n)
# s = "hello How are you ? how are you doing ?"
# l = s.lower().split(" ")
# d = {word: l.count(word) for word in l}
# print(d)

#Flatten List
# l = ["Mango","Apple","Banana"]
# d = [item for sub in ["Mango","Apple","Banana"] for item in sub]
# d = [item for sub in l for item in sub]
# print(d)

#range Generator practice
# n = range(1,6)
# it = iter(n)
# print(next(it))  # 1
# print(next(it))  # 2


# Even=0
# Odd=0
# for i in range(1,6):
#     num = int(input("enter the num :"))
#     if num%2==0:
#         print("Even: ",num)
#         Even+=1
#     else:
#         print("Odd: ",num)   
#         Odd+=1 

# print("Even Count :",Even)
# print("Odd Count :",Odd)




