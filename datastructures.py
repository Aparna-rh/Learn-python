# # #list
# # a=[1,2,3,4]
# # print(a)
# # b=['apple',1,2,4.9]
# # print(b)
# # h = ["apple"]
# # print(h)

# # #using list() constructor
# # c = list((1,2,'apple'))
# # d = list("GFGG")
# # print(c)
# # print(d)

# # #creating list with repeating elements
# # x = [2] * 5
# # y = ["apple"] * 7
# # print(x)
# # print(y)

# # #accesing list elements
# # l = [10, 20, 30, 40, 50]
# # print(l[0])    
# # print(l[-1])
# # print(l[1:4])   # elements from index 1 to 3

# # #adding elements into list 
# # j = []

# # j.append(10)  
# # print("After append(10):", j)  

# # j.insert(0, 5)
# # print("After insert(0, 5):", j) 

# # j.extend([15, 20, 25])  
# # print("After extend([15, 20, 25]):", j) 

# # j.clear()
# # print("After clear():",j)

# # #updating
# # up = [10, 20, 30, 40, 50]
# # up[1] = 25 
# # print(up)

# # #delete
# # ai = [10, 20, 30, 40, 50]

# # ai.remove(30)  
# # print("After remove(30):", ai)

# # popped_val = a.pop(1)  
# # print("Popped element:", popped_val)
# # print("After pop(1):", ai) 

# # del ai[0]  
# # print("After del ai[0]:", a)

# # #iteratingoverlist 
# # items = ["apple", "cherry", "oreo"]
# # for i in items:
# #     print(i)

# # #nestedlist
# # matrix = [ [1, 2, 3], [4, 5, 6],[7, 8, 9] ]
# # print(matrix[1][2])

# # #list comprehensin
# # squares = [x**2 for x in range(1, 6)]
# # print(squares)

# # #tuple
# # tup =()
# # print(tup)

# # # Using String
# # tup = ('Geeks', 'For')
# # print(tup)

# # # Using List
# # li = [1, 2, 4, 5, 6]
# # print(tuple(li))

# # # Using Built-in Function
# # tup = tuple('Geeks')
# # print(tup)

# # # Creating a Tuple with the use of loop
# # tup = ('CSC')
# # n = 5
# # for i in range(int(n)):
# #     tup = (tup,)
# #     print(tup)

# # tup = (5, 'Welcome', 7, 'Geeks')
# # print(tup)

# # # Creating a Tuple with nested tuples
# # tup1 = (0, 1, 2, 3)
# # tup2 = ('python', 'geek')
# # tup3 = (tup1, tup2)
# # print(tup3)

# # # Creating a Tuple with repetition
# # tup7 = ('Geeks',) * 3
# # print(tup7)

# # #accesing the tuples
# # # Accessing Tuple with Indexing
# # tup = tuple("Geeks")
# # print(tup[0])

# # # Accessing a range of elements using slicing
# # print(tup[1:4])  
# # print(tup[:3])

# # # Tuple unpacking
# # value= ("Hi" , "hello", "vanakkam")
# # # This line unpack values of Tuple1
# # a, b, c = value
# # print(a)
# # print(b)
# # print(c)

# # #conactenation
# # tup1 = (0, 1, 2, 3)
# # tup2 = ('Geeks', 'For', 'Geeks')

# # tup3 = tup1 + tup2
# # print(tup3)

# # #tuple unpacking with astriek 
# # tup = (1, 2, 3, 4, 5)

# # a, *b, c = tup
# # #*b collects the element in between the list
# # print(a) 
# # print(b) 
# # print(c) 

# # #deleting 
# # tupleeee = (0,1,2,3)
# # del tupleeee

# # print(tupleeee)


# #set
# set1 = {1, 2, 3, 4}
# print(set1)

# #using set() func
# set1 = set()
# print(set1)

# set1 = set("GeeksForGeeks")
# print(set1)

# # Creating a Set with the use of a List
# set1 = set(["Geeks", "For", "Geeks"])
# print(set1)

# # Creating a Set with the use of a tuple
# tup = ("Geeks", "for", "Geeks")
# print(set(tup))

# # Creating a Set with the use of a dictionary
# d = {"Geeks": 1, "for": 2, "Geeks": 3}
# print(set(d))



# set1 = {3, 1, 4, 1, 5, 9, 2}
# print(set1)  # Output may vary: {1, 2, 3, 4, 5, 9}
# # Unindexed: Accessing elements by index is not possible
# # This will raise a TypeError
# try:
#     print(set1[0])
# except TypeError as e:
#     print(e) 

# #aading
# # Creating a set
# set1 = {1, 2, 3}

# # Add one item
# set1.add(4)

# # Add multiple items
# set1.update([5, 6])

# print(set1)

# #accesing through loops
# set1 = set(["Geeks", "For", "Geeks."])

# # Accessing element using For loop
# for i in set1:
#     print(i, end=" ")

# # Checking the element# using in keyword
# print("Geeks" in set1)


# #frozenset 
g = frozenset([1,23,4])
print(g)

h = {1,2,3,4}
print(frozenset(h))

#dictinory 
d = {1:"Hello", 2:"Hi", 3:"Welcome"}
print(d)

y= dict(a="Hi", b="hello")
print(y)

#iterrating
d = {1: 'Geeks', 2: 'For', 'age':22}

# Iterate over keys
for key in d:
    print(key)

# Iterate over values
for value in d.values():
    print(value)

# Iterate over key-value pairs
for key, value in d.items():
    print(f"{key}: {value}")


#accesing
d = { "name": "Prajjwal", 1: "Python", (1, 2): [1,2,4] }

# Access using key
print(d["name"])

# Access using get()
print(d.get("name"))

d = {1: 'Geeks', 2: 'For', 3: 'Geeks'}

# Adding a new key-value pair
d["age"] = 22

# Updating an existing value
d[1] = "Python dict"

print(d)

d = {1: 'Geeks', 2: 'For', 3: 'Geeks', 'age':22}

# Using del to remove an item
del d["age"]
print(d)

# Using pop() to remove an item and return the value
val = d.pop(1)
print(val)

# Using popitem to removes and returns
# the last key-value pair.
key, val = d.popitem()
print(f"Key: {key}, Value: {val}")

# Clear all items from the dictionary
d.clear()
print(d)
