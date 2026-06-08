from flask import request, jsonify
from app import app, db
from models import Student


@app.route("/")
def home():
    return {
        "message": "Student Management API Running Successfully"
    }


# CREATE STUDENT
@app.route("/students", methods=["POST"])
def add_student():

    data = request.get_json()

    student = Student(
        name=data["name"],
        email=data["email"],
        department=data["department"]
    )

    db.session.add(student)
    db.session.commit()

    return jsonify({
        "message": "Student Added Successfully"
    })


# GET ALL STUDENTS
@app.route("/students", methods=["GET"])
def get_students():

    students = Student.query.all()

    return jsonify([
        student.to_dict()
        for student in students
    ])


# GET SINGLE STUDENT
@app.route("/students/<int:id>", methods=["GET"])
def get_student(id):

    student = Student.query.get(id)

    if not student:
        return jsonify({
            "message": "Student Not Found"
        }), 404

    return jsonify(student.to_dict())


# UPDATE STUDENT
@app.route("/students/<int:id>", methods=["PUT"])
def update_student(id):

    student = Student.query.get(id)

    if not student:
        return jsonify({
            "message": "Student Not Found"
        }), 404

    data = request.get_json()

    student.name = data.get("name", student.name)
    student.email = data.get("email", student.email)
    student.department = data.get("department", student.department)

    db.session.commit()

    return jsonify({
        "message": "Student Updated Successfully"
    })


# DELETE STUDENT
@app.route("/students/<int:id>", methods=["DELETE"])
def delete_student(id):

    student = Student.query.get(id)

    if not student:
        return jsonify({
            "message": "Student Not Found"
        }), 404

    db.session.delete(student)
    db.session.commit()

    return jsonify({
        "message": "Student Deleted Successfully"
    })


# SEARCH BY DEPARTMENT
@app.route("/students/search", methods=["GET"])
def search_students():

    department = request.args.get("department")

    students = Student.query.filter_by(
        department=department
    ).all()

    return jsonify([
        student.to_dict()
        for student in students
    ])