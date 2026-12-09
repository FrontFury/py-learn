# Python Common Error Types & How to Fix Them (Day 15)
# Prepared for: Estiak Ahamed Tasin

# 1. SyntaxError
# Incorrect: print 'hello world'  (Missing parentheses in Python 3)
print("1. SyntaxError Fixed:", "hello world")


# 2. NameError (অঘোষিত ভেরিয়েবল ব্যবহার করলে)
try:
    print(age)
except NameError as e:
    print("2. Caught NameError:", e)
age = 24
print("   NameError Fixed -> age:", age)


# 3. IndexError (লিস্টের ইনডেক্স সীমার বাইরে অ্যাক্সেস করলে)
numbers = [1, 2, 3, 4, 5]
try:
    print(numbers[5])
except IndexError as e:
    print("3. Caught IndexError:", e)
print("   IndexError Fixed -> numbers[4]:", numbers[4])


# 4. ModuleNotFoundError (ভুল নামের মডিউল ইমপোর্ট করলে)
try:
    import maths
except ModuleNotFoundError as e:
    print("4. Caught ModuleNotFoundError:", e)
import math
print("   ModuleNotFoundError Fixed -> math module imported successfully")


# 5. AttributeError (মডিউলে নেই এমন অ্যাট্রিবিউট কল করলে)
try:
    print(math.PI)
except AttributeError as e:
    print("5. Caught AttributeError:", e)
print("   AttributeError Fixed -> math.pi:", math.pi)


# 6. KeyError (ডিকশনারিতে নেই এমন কী অ্যাক্সেস করলে)
user = {"name": "Estiak Ahamed Tasin", "age": 24, "country": "Bangladesh"}
try:
    print(user["county"])
except KeyError as e:
    print("6. Caught KeyError:", e)
print("   KeyError Fixed -> user['country']:", user["country"])


# 7. TypeError (অসামঞ্জস্যপূর্ণ ডেটা টাইপের মধ্যে অপারেশন করলে)
try:
    print(4 + "3")
except TypeError as e:
    print("7. Caught TypeError:", e)
print("   TypeError Fixed -> 4 + int('3'):", 4 + int("3"))
print("   TypeError Fixed -> 4 + float('3'):", 4 + float("3"))


# 8. ImportError (মডিউল থেকে ভুল নামের ফাংশন ইমপোর্ট করলে)
try:
    from math import power
except ImportError as e:
    print("8. Caught ImportError:", e)
from math import pow
print("   ImportError Fixed -> pow(2, 3):", pow(2, 3))


# 9. ValueError (সঠিক টাইপ কিন্তু অগ্রহণযোগ্য মান দিলে)
try:
    print(int("12a"))
except ValueError as e:
    print("9. Caught ValueError:", e)
print("   ValueError Fixed -> int('12'):", int("12"))


# 10. ZeroDivisionError (শূন্য দিয়ে ভাগ করলে)
try:
    print(1 / 0)
except ZeroDivisionError as e:
    print("10. Caught ZeroDivisionError:", e)
