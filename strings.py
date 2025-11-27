s1 = 'ABC'  # single quote
s2 = "ABC"  # double quote
print(s1)
print(s2)

s = """I am Learning
Python String and condition statements"""
print(s)
s = '''I'm a 
Girl'''
print(s)

#indexing
s = "ItsMeAparna"
print(s[0])   # first character
print(s[4])   # 5th character

#string slicing
s = "HiMyselfAparna"
print(s[1:4])    # characters from index 1 to 3
print(s[:3])     # from start to index 2
print(s[3:])     # from index 3 to end
print(s[::-1])   # reverse string

#string iteration
s = "Python"
for char in s:
    print(char)

#string immutabilty
s = "greatMrSteeve"
s = "G" + s[1:]   # create new string
print(s)

#deleting a string
s = "Henderson"
del s

#updating a string
s = "hello Nancy"
s1 = "H" + s[1:]                   # update first character
s2 = s.replace("Nancy", "Mike nd eleven")  # replace word
print(s1)
print(s2)

#common string method

#len
s = "Stranger things"
print(len(s))

#uppercase nd lowercase
s = "Hello World"
print(s.upper())
print(s.lower())

#strip nd replace
s = "   bcd   "
print(s.strip())    

s = "Python is fun"
print(s.replace("fun", "awesome"))

#concatenation
s1 = "Hello"
s2 = "World"
print(s1 + " " + s2)

#repeatition
s = "Hello "
print(s * 3)

#Formatting
name = "Alice"
age = 22
print(f"Name: {name}, Age: {age}")

s = "My name is {} and I am {} years old.".format("Alice", 22)
print(s)

#string membership tetsing
s = "GeeksforGeeks"
print("Geeks" in s)
print("GfG" in s)