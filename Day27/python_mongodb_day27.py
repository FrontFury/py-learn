# Python with MongoDB (pymongo & dnspython) — Complete CRUD Examples (Day 27)
# Prepared for: Estiak Ahamed Tasin

import os
import pymongo
from bson.objectid import ObjectId
from flask import Flask

# ==========================================
# 1. CONNECTING TO MONGODB CLUSTER
# ==========================================
# Install first: pip install pymongo dnspython
MONGODB_URI = "mongodb+srv://asabeneh:your_password_goes_here@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority"
client = pymongo.MongoClient(MONGODB_URI)
print("Default Databases:", client.list_database_names())

# Create/Access database
db = client["thirty_days_of_python"]


# ==========================================
# 2. INSERTING DOCUMENTS
# ==========================================
db.students.insert_one({
    "name": "Asabeneh",
    "country": "Finland",
    "city": "Helsinki",
    "age": 250,
})

students = [
    {"name": "David", "country": "UK", "city": "London", "age": 34},
    {"name": "John", "country": "Sweden", "city": "Stockholm", "age": 28},
    {"name": "Sami", "country": "Finland", "city": "Helsinki", "age": 25},
]
db.students.insert_many(students)


# ==========================================
# 3. FIND, QUERY, PROJECTION, LIMIT & SORT
# ==========================================
print("First student:", db.students.find_one())

# Find with projection
for s in db.students.find({}, {"_id": 0, "name": 1, "country": 1}):
    print(s)

# Find with query modifier ($gt)
for s in db.students.find({"age": {"$gt": 30}}):
    print("Age > 30:", s)

# Sort descending & limit
for s in db.students.find().sort("name", -1).limit(3):
    print("Sorted desc:", s)


# ==========================================
# 4. UPDATE, DELETE & DROP
# ==========================================
db.students.update_one({"age": 250}, {"$set": {"age": 38}})
db.students.delete_one({"name": "John"})
# db.students.drop()  # Uncomment to drop the collection


# ==========================================
# 5. FLASK APP ENTRYPOINT
# ==========================================
app = Flask(__name__)
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)
