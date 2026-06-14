#1
# name = "Kishan"
# print(name.upper())
# print(name.lower())
# print(name.title())

#2 String Initailizations
# n1 = 'Kishan Rabari'
# print(n1)

# n2 = "Kishan"
# print(n2)

# text1 = '''Hello,How are you?
# I am fine.Thank you!'''
# print(text1)

# text2 = """Hello,How are you?
# I am fine.Thank you!"""
# print(text2)

# myself = "I'm Kishan"
# # myself = 'I'm Kishan' # Error
# print(myself)

#3 String Concatenation
# first_name = "Kishan"   
# last_name = "Rabari"
# full_name = first_name + " " + last_name
# print(full_name)

#4 String Methods Questions

# email = "kishanrabari@gmail.com"
# print(email.endswith(".com"))  
# print(email.startswith("kishan"))  

# print(email.count("a"))

# print(email.replace("kishan", "kiran"))
# print(email.find("r"))
# print(email.find("z"))  # This return -1 even if 'z' is not in the string
# print(email.index("r"))
# print(email.index("z"))  # This give an error because 'z' is not in the string

# #split() method
# print(email.split("@"))
# print(email.split("."))
# print(email.split("r"))

# # split() for loop
# for part in email.split("@"):
#     print(part)

# #split() with Join() in loop
# s = "Hello,How,are,you"
# new_s = "-".join(s)
# print(new_s)
# for part in s.split(","):
    # print("-".join(part))
    # print(part,"-",end="")

#split() new concept
# url = "https://www.example.com/home/login"
# domain = url.split("//")[1].split("/")[0]
# print(domain)   # Output: www.example.com

#word count using split()
# sentence = "Python is great and Python is easy to learn"
# words = sentence.split()
# word_count = len(words)
# print(f"Word count: {word_count}")



#strip() method (l means leading or left, r means trailing or right)
# text = "   Hello, World!   "
# print(text.strip())  # Removes front and back whitespace
# print(text.lstrip()) # Removes front whitespace   
# print(text.rstrip()) # Removes back whitespace


# l=['HELLO','HOW','ARE','YOU','?']

# s = str("-".join(l))
# print(s)