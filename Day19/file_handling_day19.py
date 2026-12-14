# Python File Handling (.txt, .json, .csv, .xml) — Complete Examples (Day 19)
# Prepared for: Estiak Ahamed Tasin

import os
import json
import csv
import xml.etree.ElementTree as ET

# Ensure working directory for demo files
os.makedirs("./files", exist_ok=True)

# ==========================================
# 1. TEXT FILE HANDLING (Read, Write, Append, Delete)
# ==========================================
with open("./files/reading_file_example.txt", "w", encoding="utf-8") as f:
    f.write("This is an example to show how to open a file and read.\nThis is the second line of the text.")

# read()
f = open("./files/reading_file_example.txt", encoding="utf-8")
print("1. Full read():\n", f.read())
f.close()

# read(10) & readline()
with open("./files/reading_file_example.txt", encoding="utf-8") as f:
    print("\n2. First 10 chars:", f.read(10))

with open("./files/reading_file_example.txt", encoding="utf-8") as f:
    print("   First line    :", f.readline().strip())

# readlines() & splitlines()
with open("./files/reading_file_example.txt", encoding="utf-8") as f:
    print("3. readlines()   :", f.readlines())

with open("./files/reading_file_example.txt", encoding="utf-8") as f:
    print("   splitlines()  :", f.read().splitlines())

# Append ('a') and Write ('w')
with open("./files/reading_file_example.txt", "a", encoding="utf-8") as f:
    f.write("\nThis text has to be appended at the end")

with open("./files/writing_file_example.txt", "w", encoding="utf-8") as f:
    f.write("This text will be written in a newly created file")

# Delete file safely using os.path.exists() and os.remove()
temp_path = "./files/example.txt"
with open(temp_path, "w", encoding="utf-8") as f:
    f.write("Sample text to delete")

if os.path.exists(temp_path):
    os.remove(temp_path)
    print("4. Deleted ./files/example.txt successfully.")
else:
    print("4. The file does not exist")


# ==========================================
# 2. JSON FILE HANDLING (loads, dumps, dump)
# ==========================================
person_json = """{
    "name": "Estiak Ahamed Tasin",
    "country": "Bangladesh",
    "city": "Dhaka",
    "skills": ["Python", "JavaScript", "React"]
}"""

# JSON string to Dictionary
person_dct = json.loads(person_json)
print("\n5. JSON to Dict:", type(person_dct), "-> Name:", person_dct["name"])

# Dictionary to JSON string
person = {
    "name": "Asabeneh",
    "country": "Finland",
    "city": "Helsinki",
    "skills": ["JavaScript", "React", "Python"]
}
person_json_str = json.dumps(person, indent=4)
print("   Dict to JSON:", type(person_json_str))
print(person_json_str)

# Save Dictionary as JSON file
with open("./files/json_example.json", "w", encoding="utf-8") as f:
    json.dump(person, f, ensure_ascii=False, indent=4)


# ==========================================
# 3. CSV FILE HANDLING
# ==========================================
with open("./files/csv_example.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "country", "city", "skills"])
    writer.writerow(["Asabeneh", "Finland", "Helsinki", "JavaScript"])

print("\n6. Reading CSV:")
with open("./files/csv_example.csv", encoding="utf-8") as f:
    csv_reader = csv.reader(f, delimiter=",")
    line_count = 0
    for row in csv_reader:
        if line_count == 0:
            print(f"   Column names are: {", ".join(row)}")
            line_count += 1
        else:
            print(f"   {row[0]} is a teacher. He lives in {row[1]}, {row[2]}.")
            line_count += 1
    print(f"   Number of lines: {line_count}")


# ==========================================
# 4. XML FILE HANDLING
# ==========================================
xml_data = """<?xml version="1.0"?>
<person gender="male">
  <name>Asabeneh</name>
  <country>Finland</country>
  <city>Helsinki</city>
  <skills>
    <skill>JavaScript</skill>
    <skill>React</skill>
    <skill>Python</skill>
  </skills>
</person>"""

with open("./files/xml_example.xml", "w", encoding="utf-8") as f:
    f.write(xml_data)

tree = ET.parse("./files/xml_example.xml")
root = tree.getroot()
print("\n7. Reading XML:")
print("   Root tag :", root.tag)
print("   Attribute:", root.attrib)
for child in root:
    print("   field    :", child.tag)
