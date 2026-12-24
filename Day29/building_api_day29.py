# Building a RESTful API with Flask & MongoDB (Day 29)
# Prepared for: Estiak Ahamed Tasin

from flask import Flask, Response, request
from bson.objectid import ObjectId
from bson.json_util import dumps
from datetime import datetime
import pymongo
import os

app = Flask(__name__)

# MongoDB Connection
MONGODB_URI = "mongodb+srv://asabeneh:your_password@30daysofpython-twxkr.mongodb.net/test?retryWrites=true&w=majority"
client = pymongo.MongoClient(MONGODB_URI)
db = client["thirty_days_of_python"]


@app.route("/api/v1.0/students", methods=["GET"])
def students():
    student_list = list(db.students.find())
    return Response(dumps(student_list), mimetype="application/json")


@app.route("/api/v1.0/students/<id>", methods=["GET"])
def single_student(id):
    student = db.students.find({"_id": ObjectId(id)})
    return Response(dumps(student), mimetype="application/json")


@app.route("/api/v1.0/students", methods=["POST"])
def create_student():
    student = {
        "name": request.form["name"],
        "country": request.form["country"],
        "city": request.form["city"],
        "birthyear": request.form["birthyear"],
        "skills": request.form["skills"].split(", "),
        "bio": request.form["bio"],
        "created_at": datetime.now(),
    }
    db.students.insert_one(student)
    return Response(dumps({"result": "A new student has been created"}), mimetype="application/json")


@app.route("/api/v1.0/students/<id>", methods=["PUT"])
def update_student(id):
    query = {"_id": ObjectId(id)}
    updated_student = {
        "$set": {
            "name": request.form["name"],
            "country": request.form["country"],
            "city": request.form["city"],
            "birthyear": request.form["birthyear"],
            "skills": request.form["skills"].split(", "),
            "bio": request.form["bio"],
            "created_at": datetime.now(),
        }
    }
    db.students.update_one(query, updated_student)
    return Response(dumps({"result": "Student updated successfully"}), mimetype="application/json")


@app.route("/api/v1.0/students/<id>", methods=["DELETE"])
def delete_student(id):
    db.students.delete_one({"_id": ObjectId(id)})
    return Response(dumps({"result": "Student deleted successfully"}), mimetype="application/json")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)
