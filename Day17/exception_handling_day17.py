# Python Exception Handling, Packing/Unpacking, Spreading, Enumerate & Zip (Day 17)
# Prepared for: Estiak Ahamed Tasin

# ==========================================
# 1. EXCEPTION HANDLING (try, except, else, finally)
# ==========================================
try:
    print(10 + "5")
except:
    print("1. Basic except: Something went wrong")

try:
    name = "Estiak"
    year_born = "2002"
    age = 2026 - int(year_born)
    print(f"   You are {name}. And your age is {age}.")
except TypeError:
    print("   Type error occurred")
except ValueError:
    print("   Value error occurred")
except ZeroDivisionError:
    print("   Zero division error occurred")
else:
    print("   else block: Ran smoothly with the try block")
finally:
    print("   finally block: I always run.")

try:
    print(10 / 0)
except Exception as e:
    print("   Caught general Exception:", e)


# ==========================================
# 2. UNPACKING (* for Lists/Tuples, ** for Dictionaries)
# ==========================================
def sum_of_five_nums(a, b, c, d, e):
    return a + b + c + d + e

lst = [1, 2, 3, 4, 5]
print("\n2. Unpacked list sum:", sum_of_five_nums(*lst))

args = [2, 7]
print("   Unpacked range   :", list(range(*args)))

countries = ["Finland", "Sweden", "Norway", "Denmark", "Iceland"]
fin, sw, nor, *rest = countries
print("   Unpacked list    :", fin, sw, nor, rest)

numbers = [1, 2, 3, 4, 5, 6, 7]
one, *middle, last = numbers
print("   Middle unpacked  :", one, middle, last)

def unpacking_person_info(name, country, city, age):
    return f"{name} lives in {country}, {city}. He is {age} years old."

dct = {"name": "Estiak", "country": "Bangladesh", "city": "Dhaka", "age": 24}
print("   Unpacked dict    :", unpacking_person_info(**dct))


# ==========================================
# 3. PACKING (*args and **kwargs)
# ==========================================
def sum_all(*args):
    return sum(args)

print("\n3. Packed *args sum :", sum_all(1, 2, 3, 4, 5, 6, 7))

def packing_person_info(**kwargs):
    for key, val in kwargs.items():
        print(f"   {key} = {val}")
    return kwargs

print("   Packed **kwargs:")
packing_person_info(name="Estiak", country="Bangladesh", city="Dhaka", age=24)


# ==========================================
# 4. SPREADING IN PYTHON
# ==========================================
lst_one = [1, 2, 3]
lst_two = [4, 5, 6, 7]
combined = [0, *lst_one, *lst_two]
print("\n4. Spread list:", combined)


# ==========================================
# 5. ENUMERATE & ZIP
# ==========================================
print("\n5. Enumerate:")
for index, country in enumerate(countries):
    if country == "Finland":
        print(f"   The country {country} has been found at index {index}")

fruits = ["banana", "orange", "mango", "lemon", "lime"]
vegetables = ["Tomato", "Potato", "Cabbage", "Onion", "Carrot"]
fruits_and_veges = [{"fruit": f, "veg": v} for f, v in zip(fruits, vegetables)]
print("   Zipped list:", fruits_and_veges)
