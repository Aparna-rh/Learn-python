#swapping of 2 numbers by using variable
# a,b = 5,10
# a,b = b,a
# print(a,b)
# print(b,a)

#counting characters in a string
# name = "aparna"
# length = len(name)
# print(length)

#program to accept percentagefrom the user and display grades based on the criteria

# percentage = int(input("Enter your marks"))
# if percentage >90:
#     print("Grade is A")
# elif percentage >80 and percentage<=90:
#     print("Grade is B")
# elif percentage >=60 and percentage <=80:
#     print("Grade is C")
# else:
#     print("Grade is D")

#program to accept the price of the bike from the user and display the road tax to be paid based on the criteria

# tax=0
# price = int(input("Enter the price of the bike:"))
# if price >100000:
#     tax = 15/100 *price
# elif price >50000 and price <=100000:
#     tax = 10/100 *price
# else:
#     tax = 5/100*price
#     print("Tax of the bike :", tax )

#pgm to check whether the given year is leap year or not

# year = int(input("Enter the year:"))
# if year %400 ==0:
#     if year %100 ==0:
#         print("leap year")
#     else:
#         print("not a leap year")
# else:
#     if year % 4 ==0:
#         print("leap year")
#     else:
#         print("Not a leap year")

#pgm to accept the number from 1 to 7 and display the days of the week
# num = int(input("Enter the number between 1 to 7:" ))
# if num==1:
#     print("Sunday")
# elif num==2:
#     print("Monday")
# elif num ==3 :
#     print("Tuesday")
# elif num ==4 :
#     print("Wednesday ")
# elif num == 5:
#     print("Thurday")
# elif num == 6:
#     print("Friday")
# elif num == 7:
#     print("Saturday")
# else:
#     print("Enter the valid number")


#odd or even
# number = int(input("Enter the number:"))
# if number %2==0:
#     print("Even")
# else:
#     print("odd")

#factorial of the number 
# number = int(input("enter the number:"))
# factorial = 1 #usually starts with 1

# for i in range (1,number+1):
#     factorial*= i
# print (f"the factorial of {number} is {factorial}")

# #fibonacci series
# n = int(input("enter the number"))
# a,b = 0,1

# for i in range (n):
#     print(a, end =" ")
#     a,b = b, a+b

#prime
n = int(input("Enter the number:"))
if n <2:
    print("not a prime")
else:
    for i in range(2, n):
        if n% i ==0:
            print("Not a prime")
            break
    else:
        print("prime")
            
