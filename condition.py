#if condition
age =18
if age >=18:
    print("Eligible to vote")

#if-else
age = 20
if age >=12:
    print("pay for ticket")
else:
    print("Free Travel")

#elif
age = 20
if age <=10:
    print("young")
elif age <=20:
    print("Teen")
elif age <=35:
    print("young adult")
else:
    print("adult")

#nested if
age = 30
is_member = True

if age >=40:
    if is_member :
        print("30% discount")
    else:
        print("20% discount")
else:
    print("no discount")


#match case
number = 2
match number:
    case 1:
        print("One")
    case 2 | 3:
        print("Two or Three")
    case _:
        print("Other number")

#ternary operator
marks = 45
res = "Pass" if marks >= 40 else "Fail"
print(f"Result: {res}")