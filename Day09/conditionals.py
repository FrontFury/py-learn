# Python Conditionals — Complete Examples

# 1. If Condition (শর্ত সত্য হলে কোড চলবে)
a = 3
if a > 0:
    print("A is a positive number")


# 2. If ... Else Condition (শর্ত সত্য হলে if, মিথ্যা হলে else চলবে)
b = -5
if b > 0:
    print("B is a positive number")
else:
    print("B is a negative number")


# 3. If ... Elif ... Else Condition (একাধিক শর্ত যাচাই)
score = 85
if score >= 90:
    print("Grade: A+")
elif score >= 80:
    print("Grade: A")
elif score >= 70:
    print("Grade: B")
elif score >= 60:
    print("Grade: C")
else:
    print("Grade: F")


# 4. Short Hand If-Else / Ternary Operator (এক লাইনে সংক্ষিপ্ত শর্ত)
num = 10
print("Positive") if num > 0 else print("Negative or Zero")

status = "Even" if num % 2 == 0 else "Odd"
print(f"{num} is {status}")


# 5. Nested Conditions (একটি শর্তের ভেতরে আরেকটি শর্ত)
x = 12
if x > 0:
    if x % 2 == 0:
        print("x is a positive and even integer")
    else:
        print("x is a positive and odd integer")
elif x == 0:
    print("x is zero")
else:
    print("x is a negative number")


# 6. Logical Operator: 'and' (দুটি শর্তই সত্য হতে হবে)
age = 25
has_license = True
if age >= 18 and has_license:
    print("You are eligible to drive!")
else:
    print("You cannot drive.")


# 7. Logical Operator: 'or' (যেকোনো একটি শর্ত সত্য হলেই হবে)
user = "James"
access_level = 3
if user == "admin" or access_level >= 4:
    print("Access granted!")
else:
    print("Access denied!")


# 8. Logical Operator: 'not' (শর্তের বিপরীত ফলাফল)
is_raining = False
if not is_raining:
    print("It is a sunny day, let's go outside!")
