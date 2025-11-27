print("=" *50)
print("SETS - No duplicates, Unordered")
print("=" * 50)

#creating sets
numbers = {1,2,3,3,4}
print(f"Duplicated removed from set :{numbers}")

Fruits ={"Apple", "Banana", "Cherry"}
print(f"unorded set : {Fruits}")

Fruits.add("Guava")
print(f"After adding: {Fruits}")

Fruits.remove("Banana") #error if exists
Fruits.discard("grapes") #it will not showw error if the element does not exist
print(f"After removing: {Fruits}")

#set operation
set1 = {1,2,3,4,}
set2 = {3,4,5,6}
print(f"set1:{set1}")
print(f"set2:{set2}")
print(f"union:{set1 | set2}")
print(f"Intersection: {set1 & set2}")
print(f"Difference: {set1 - set2}") #in set1 but not set2
print(f"symmetric Difference:{set1 ^ set2}") #in either but not both

print("\n")

print("=" *50)
print("DICTIONARIES - Key:value pairs")
print("=" *50)

#create dictionary 
student = {
    "Name": "Aparna",
    "Age":19,
    "grade":"A+"
    }
print(f"Students Details : {student}")
print(f"Name : {student["Name"]}")
print(f"Age : {student.get("Age")}")
print(f"City:{"city", "Not found"}")

#Dictionary methods
print(f"key:{student.keys()}")
print(f"values:{student.values()}")
print(f"Items:{student.items()}")

#adding/updating
student["Name"]= "Anu"
student["Age"]=20
print(f"updates:{student}")

#remove
remove = student.pop("grade")
print(f"after removing : {student}")

#looping
for key,values in student.items():
    print(f"{key}:{values}")

if "name" in student:
    print("name exists")
else:
    print("No such key found!!")

#nested dictionary
Students = {
    "student1":{"name": "Dustin", "age":20},
    "student2":{"name":"Steeve","age":25}
}
print(f"Nested dictionary:{Students}")

print("\n" + "=" * 50)
print("LIST COMPREHENSIONS - Compact way to create lists")
print("=" * 50)

# Basic syntax: [expression for item in iterable]
numbers = [1,2,3,4]
squares = [x**2 for x in numbers]
print(f"Squares:{squares}")

even =[x for x in numbers if x%2 ==0]
print(f"Even numbers:{even}")

doubled_evens = [x**2 for x in numbers if x%2 == 0]
print(f"doubled evens : {doubled_evens}")

words = ["Hi","Myself","Aparna"]
uppercase = [word.upper() for word in words]
print(f"uppercase:{uppercase}")

matrix =[i*j for j in range (1,4) for i in range(1,4)]
print(f"Matrix multiplication:{matrix}")

print("\n" + "=" * 50)
print("DICTIONARY COMPREHENSIONS")
print("=" * 50)

numbers = [1,2,3,4,5]
squares= {x:x**2 for x in numbers}
print(f"squares:{squares}")

keys = ["a", "b", "c"]
values = [1, 2, 3]
combined = {keys[i]: values[i] for i in range(len(keys))}
print(f"Combined: {combined}")