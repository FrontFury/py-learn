# Python Functions — Complete Examples (Day 11)
# Author / Student: Estiak Ahamed Tasin

# 1. Declaring and Calling a Function without Parameters
def generate_full_name():
    first_name = "Estiak Ahamed"
    last_name = "Tasin"
    full_name = first_name + " " + last_name
    print("Full Name (print):", full_name)

generate_full_name()


# 2. Function Returning a Value (return statement)
def add_two_numbers():
    num_one = 2
    num_two = 3
    return num_one + num_two

print("Returned Sum:", add_two_numbers())


# 3. Function with Single Parameter
def greetings(name):
    return f"{name}, welcome to Python for Everyone!"

print(greetings("Estiak Ahamed Tasin"))

def area_of_circle(r):
    PI = 3.14
    return PI * r ** 2

print("Area of circle (r=10):", area_of_circle(10))


# 4. Function with Multiple Parameters
def calculate_age(current_year, birth_year):
    return current_year - birth_year

print("Age:", calculate_age(2026, 2002))


# 5. Passing Arguments with Key and Value (Order does not matter)
def subtract_numbers(num1, num2):
    return num1 - num2

print("Key-Value Argument Result:", subtract_numbers(num2=4, num1=10))


# 6. Returning Different Data Types (Boolean & List)
def is_even(n):
    if n % 2 == 0:
        return True
    return False

print("Is 10 even?", is_even(10))
print("Is 7 even?", is_even(7))

def find_even_numbers(n):
    evens = []
    for i in range(n + 1):
        if i % 2 == 0:
            evens.append(i)
    return evens

print("Even numbers up to 10:", find_even_numbers(10))


# 7. Function with Default Parameters
def weight_of_object(mass, gravity=9.81):
    weight = round(mass * gravity, 2)
    return f"{weight} N"

print("Weight on Earth (default gravity):", weight_of_object(100))
print("Weight on Moon (custom gravity):", weight_of_object(100, 1.62))


# 8. Arbitrary Number of Arguments (*args)
def sum_all_nums(*nums):
    total = 0
    for num in nums:
        total += num
    return total

print("Sum of (2, 3, 5, 10):", sum_all_nums(2, 3, 5, 10))


# 9. Normal Parameter + *args
def generate_groups(team, *members):
    print(f"{team}: {', '.join(members)}")

generate_groups("Team-1", "Estiak", "Ahamed", "Tasin")


# 10. Dictionary Unpacking (**)
def greet(name, location):
    print(f"Hi there {name}, how is the weather in {location}?")

person_info = {"name": "Estiak Ahamed Tasin", "location": "Dhaka"}
greet(**person_info)


# 11. Arbitrary Number of Named Arguments (**kwargs)
def show_named_args(**kwargs):
    print("Received named arguments:", kwargs)
    for key, value in kwargs.items():
        print(f" * {key} = {value}")

show_named_args(name="Estiak Ahamed Tasin", role="Developer", country="Bangladesh")


# 12. Function as a Parameter of Another Function
def cube_number(n):
    return n ** 3

def apply_function(func, value):
    return func(value)

print("Passing function as parameter:", apply_function(cube_number, 3))
