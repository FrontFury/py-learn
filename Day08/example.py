# 1. Creating a Dictionary
empty_dict = {}
student = {
    "name": "Rahim",
    "age": 22,
    "department": "CSE",
    "skills": ["Python", "SQL", "Git"],
    "is_active": True
}
print("Student Dictionary:", student)

# 2. Dictionary Length
print("Total keys:", len(student))

# 3. Accessing Items (bracket notation vs get())
print("Name:", student["name"])
print("First Skill:", student["skills"][0])
print("City (using get):", student.get("city"))          # Returns None instead of KeyError
print("City (with default):", student.get("city", "Dhaka"))

# 4. Adding & Modifying Items
student["university"] = "BUET"   # Add new key-value pair
student["age"] = 23              # Modify existing value
student["skills"].append("Django")
print("Updated Student:", student)

# 5. Checking if a Key Exists
print("Has 'department' key?", "department" in student)
print("Has 'grade' key?", "grade" in student)

# 6. Getting Keys, Values, and Items
print("Keys:", list(student.keys()))
print("Values:", list(student.values()))
print("Items:", list(student.items()))

# 7. Looping Through a Dictionary
for key, value in student.items():
    print(f"{key} -> {value}")

# 8. Copying a Dictionary
student_copy = student.copy()

# 9. Removing Items (pop, popitem, del) & Clearing
removed_dept = student.pop("department")  # Removes specific key
print("Removed department:", removed_dept)

last_item = student.popitem()             # Removes the last inserted key-value pair
print("Removed last item:", last_item)

del student["is_active"]                  # Deletes specific key
print("Remaining student dict:", student)

student_copy.clear()                      # Empties the dictionary
print("Cleared copy:", student_copy)