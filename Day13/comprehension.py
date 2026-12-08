# Python List Comprehension & Lambda Functions — Complete Examples (Day 13)
# Prepared for: Estiak Ahamed Tasin

# ==========================================
# PART 1: LIST COMPREHENSION
# Syntax: [expression for i in iterable if condition]
# ==========================================

# 1. Changing a string to a list of characters
language = "Python"
chars = [i for i in language]
print("Characters list:", chars)


# 2. Generating numbers, squares, and list of tuples
numbers = [i for i in range(11)]
print("Numbers (0 to 10):", numbers)

squares = [i * i for i in range(11)]
print("Squares (0 to 10):", squares)

num_tuples = [(i, i * i) for i in range(11)]
print("List of tuples:", num_tuples)


# 3. Filtering with 'if' condition (Even, Odd, Positive Even)
even_numbers = [i for i in range(21) if i % 2 == 0]
print("Even numbers (0-20):", even_numbers)

odd_numbers = [i for i in range(21) if i % 2 != 0]
print("Odd numbers (0-20) :", odd_numbers)

mixed_numbers = [-8, -7, -3, -1, 0, 1, 3, 4, 5, 7, 6, 8, 10]
positive_even = [i for i in mixed_numbers if i % 2 == 0 and i > 0]
print("Positive even numbers:", positive_even)


# 4. Conditional expression (if-else) inside List Comprehension
labels = ["Even" if i % 2 == 0 else "Odd" for i in range(6)]
print("Even/Odd labels (0-5):", labels)


# 5. Flattening a two-dimensional array (2D list -> 1D list)
list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened_list = [number for row in list_of_lists for number in row]
print("Flattened 1D list:", flattened_list)


# ==========================================
# PART 2: LAMBDA FUNCTIONS (Anonymous Functions)
# Syntax: lambda param1, param2: expression
# ==========================================

# 6. Basic Lambda Function
add_two_nums = lambda a, b: a + b
print("\nLambda sum (2 + 3):", add_two_nums(2, 3))

# Self-invoking Lambda Function
print("Self-invoking sum (5 + 7):", (lambda a, b: a + b)(5, 7))

# Square and Cube
square = lambda x: x ** 2
cube = lambda x: x ** 3
print("Square of 4:", square(4))
print("Cube of 3  :", cube(3))


# 7. Lambda with multiple variables
multiple_var = lambda a, b, c: a ** 2 - 3 * b + 4 * c
print("Multiple variable result (5, 5, 3):", multiple_var(5, 5, 3))


# 8. Lambda Function inside another Function
def power(x):
    return lambda n: x ** n

print("2 to the power 3:", power(2)(3))
print("2 to the power 5:", power(2)(5))
