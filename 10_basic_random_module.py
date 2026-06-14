import random

#random number between 0-1 (returns float between 0.0-1.0)
print("Random -> Random Number Between 0.0 - 1.0 :",random.random())

#random Integer number between a-b Eg:(1,100) -> inclusive
print("Randint -> Random Number Between 1 - 100 :",random.randint(1,100))

#random Number in range (start,stop,step)
print("Randrange -> Random Number in range Between 1 - 100 :",random.randrange(1,101,1))

#random Float Number in between (a,b)
print("uniform -> Random Float Number in Between 1 - 100 :",random.uniform(1,100))


# -> Working with sequences

l = [1,2,3,4,5,6,7,8,9,10]

print("Choice -> random element from sequence : ",random.choice(l))
print("Choices  ->  random k = number of elements from sequence  : ",random.choices(l,k=5)) #can Give Duplicates
print("Sample ->  random Unique number of elements from sequence : ",random.sample(l,5)) #gives Unique Element

random.shuffle(l) # Returns None
print("Shuffled List : ",l)

