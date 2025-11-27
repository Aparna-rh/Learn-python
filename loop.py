#for loop
# n=4
# for i in range(0,n):
#     print(i)

# #iterating using data structures

# #list
# li = ["Hi", "Hello","Diary"]
# for x in li:
#     print(x)

# #dictionary
# d = dict({'x':123, 'y':543})
# for y in d:
    # print(y, d[y])

#tuple
# tup=("Hi", "Hello","Diary")
# for z in tup:
#     print(z)

# #set
# set1= {10,20,24}
# for a in set1:
#     print(a)

#by using index
# li = ["Hi", "Hello","Diary"]
# for i in range (len(li)):
#     print(i)

#while loop
# count = 0
# while(count < 3):
#     count = count +1
#     print("hello Aparna")

# counter= 0
# while (counter <10):
#     counter = counter + 1
#     print ("Hey! What's up")

for i in range(1, 5):
    for j in range(i):
        print(i, end =' ')
    print()

#break statement
# for letters in "Aparna":
#     if letters == "p" or letters == "r":
#         break
# print("current letter :", letters)


#continue
for letters in "Aparna":
    if letters == "p" or letters == "r":
        continue
    print("current letter :", letters)

#break
for letter in 'Aparna':
    pass
print('Last Letter :', letter)