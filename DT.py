#numeric datatypes
a = 20
print(type(a))
b= 12.3
print(type(b))
c = 3+4j
print(type(c))

#sequence datatype
#string
s="welcome"
print("The string is", s)
print(s[1])
print(s[-1])

#list
a=[]

a=[1,2,3]
print(a)
b=["great","morning"]
print(b)

#accesing list
a=["Hi","welcome"]
print(a[0])
print(a[1])

#tuple
tup=(1,2,3)
print(tup)
print(tup[1])

#accesing tuple
print(tup[0])

#Boolean datatypes
print(type(True))
print(type(False))

#truthy or falsy values
if 1 :
    print("1 is truthy value")
if not 0:
    print("0 is falsy")

#setdatatype
s11= set()
print(s11)

s12=set("Hi")
print(s12)

s13=set(['Hi', 'welcome', 'glad'])
print(s13)

#accesing set items
set1= set(["Geeks","for","geeks"])
# print(set1)
for i in set1:
    print(i, end=" ")
# print("Geeks" in set1)

#Dictionary
d={}

d={1:"hi", 2: "hello"}
print(d)

d = {1: 'Geeks', 'name': 'For', 3: 'Geeks'}

# Accessing an element using key
print(d['name'])

# Accessing a element using get
print(d.get(3))