# Python Higher Order Functions, Closures, Decorators & Built-in HOFs (Day 14)
# Prepared for: Estiak Ahamed Tasin

from functools import reduce

# ==========================================
# 1. FUNCTION AS A PARAMETER
# ==========================================
def sum_numbers(nums):
    return sum(nums)

def higher_order_param(func, lst):
    return func(lst)

print("1. Function as parameter:", higher_order_param(sum_numbers, [1, 2, 3, 4, 5]))


# ==========================================
# 2. FUNCTION AS A RETURN VALUE
# ==========================================
def square(x):
    return x ** 2

def cube(x):
    return x ** 3

def absolute(x):
    return x if x >= 0 else -x

def higher_order_return(func_type):
    if func_type == "square":
        return square
    elif func_type == "cube":
        return cube
    elif func_type == "absolute":
        return absolute

print("2. Returned square(3)  :", higher_order_return("square")(3))
print("   Returned cube(3)    :", higher_order_return("cube")(3))
print("   Returned absolute(-3):", higher_order_return("absolute")(-3))


# ==========================================
# 3. PYTHON CLOSURES
# ==========================================
def add_ten():
    ten = 10
    def add(num):
        return num + ten
    return add

closure_result = add_ten()
print("\n3. Closure (5 + 10) :", closure_result(5))
print("   Closure (10 + 10):", closure_result(10))


# ==========================================
# 4. PYTHON DECORATORS (Single, Multiple & With Parameters)
# ==========================================
def uppercase_decorator(function):
    def wrapper():
        return function().upper()
    return wrapper

def split_string_decorator(function):
    def wrapper():
        return function().split()
    return wrapper

@uppercase_decorator
def greeting():
    return "Welcome to Python"

@split_string_decorator
@uppercase_decorator
def greeting_split():
    return "Welcome to Python"

print("\n4. Single Decorator  :", greeting())
print("   Multiple Decorator:", greeting_split())

# Decorator with parameters
def decorator_with_parameters(function):
    def wrapper_accepting_parameters(para1, para2, para3):
        function(para1, para2, para3)
        print(f"   I live in {para3}")
    return wrapper_accepting_parameters

@decorator_with_parameters
def print_full_name(first_name, last_name, country):
    print(f"   I am {first_name} {last_name}. I love Python.")

print_full_name("Estiak Ahamed", "Tasin", "Bangladesh")


# ==========================================
# 5. BUILT-IN HIGHER ORDER FUNCTIONS: map(), filter(), reduce()
# ==========================================
numbers = [1, 2, 3, 4, 5]
numbers_str = ["1", "2", "3", "4", "5"]
names = ["Estiak", "Asabeneh", "Lidiya", "Abraham"]

# map()
squares_list = list(map(lambda x: x ** 2, numbers))
ints_list = list(map(int, numbers_str))
upper_names = list(map(lambda name: name.upper(), names))
print("\n5. map() squares :", squares_list)
print("   map() integers:", ints_list)
print("   map() upper   :", upper_names)

# filter()
evens = list(filter(lambda n: n % 2 == 0, numbers))
odds = list(filter(lambda n: n % 2 != 0, numbers))
long_names = list(filter(lambda name: len(name) > 7, names))
print("   filter() evens:", evens)
print("   filter() odds :", odds)
print("   filter() long :", long_names)

# reduce()
total_sum = reduce(lambda x, y: int(x) + int(y), numbers_str)
print("   reduce() total:", total_sum)
