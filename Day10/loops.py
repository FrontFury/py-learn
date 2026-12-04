# Python Loops — Complete Examples

# 1. Basic While Loop (শর্ত সত্য থাকা পর্যন্ত কোড বারবার চলবে)
print("--- 1. Basic While Loop ---")
count = 0
while count < 5:
    print(count)
    count += 1


# 2. While ... Else Loop (লুপ শেষ হওয়ার পর else ব্লক চলবে)
print("\n--- 2. While Else Loop ---")
count = 0
while count < 5:
    print(count)
    count += 1
else:
    print("Loop ended, final count is:", count)


# 3. Break and Continue in While Loop
print("\n--- 3. Break in While Loop ---")
count = 0
while count < 5:
    print(count)
    count += 1
    if count == 3:
        break  # count ৩ হলে লুপ থেমে যাবে

print("\n--- 4. Continue in While Loop (skips 3) ---")
count = 0
while count < 5:
    if count == 3:
        count += 1
        continue  # ৩ প্রিন্ট না করে পরের ধাপে চলে যাবে
    print(count)
    count += 1


# 5. For Loop on Different Data Types (List, String, Tuple, Dictionary, Set)
print("\n--- 5. For Loop on Sequence ---")

# List
numbers = [0, 1, 2, 3, 4, 5]
for num in numbers:
    print(num, end=" ")
print()

# String
language = "Python"
for letter in language:
    print(letter, end=" ")
print()

# Tuple
tpl_numbers = (10, 20, 30)
for item in tpl_numbers:
    print(item, end=" ")
print()

# Dictionary (Keys & Values)
person = {
    "first_name": "Asabeneh",
    "last_name": "Yetayeh",
    "country": "Finland"
}
for key, value in person.items():
    print(f"{key}: {value}")

# Set
it_companies = {"Facebook", "Google", "Microsoft", "Apple"}
for company in it_companies:
    print(company, end=" | ")
print()


# 6. Break and Continue in For Loop
print("\n--- 6. Break & Continue in For Loop ---")
for number in (0, 1, 2, 3, 4, 5):
    if number == 3:
        continue  # ৩ স্কিপ করবে
    if number == 5:
        break     # ৫ এ পৌঁছালে লুপ থেমে যাবে
    print(number)


# 7. The range() Function — range(start, end, step)
print("\n--- 7. range() Function ---")
print("0 to 10:", list(range(11)))
print("1 to 10:", list(range(1, 11)))
print("Even numbers (0 to 10):", list(range(0, 11, 2)))
print("Backward (11 to 1):", list(range(11, 0, -2)))


# 8. Nested For Loop (লুপের ভেতরে লুপ)
print("\n--- 8. Nested For Loop ---")
student = {
    "name": "Rahim",
    "skills": ["Python", "SQL", "Git"]
}
for key in student:
    if key == "skills":
        for skill in student["skills"]:
            print("Skill:", skill)


# 9. For ... Else Loop
print("\n--- 9. For Else Loop ---")
for number in range(5):
    print(number, end=" ")
else:
    print("\nThe loop ended at:", number)


# 10. Pass Statement (ফাঁকা কোড ব্লকে এরর এড়াতে ব্যবহৃত হয়)
print("\n--- 10. Pass Statement ---")
for number in range(5):
    pass
print("Pass loop executed without error!")
