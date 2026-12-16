from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector
import bcrypt

app = FastAPI()


# Database connection
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="college_dbb"
)

print("Database connected successfully")


# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to my first API",
        "info": "This is second file"
    }


# Student model
class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    course: str


# Student registration model with password
class StudentRegister(BaseModel):
    name: str
    email: EmailStr
    course: str
    password: str


# Insert student
@app.post("/students")
def create_student(data: StudentCreate):

    cursor = connection.cursor()

    query = """
    INSERT INTO students (name, email, course)
    VALUES (%s, %s, %s)
    """

    values = (data.name, data.email, data.course)

    cursor.execute(query, values)
    connection.commit()
    cursor.close()

    return {
        "message": "Student inserted successfully"
    }


# Get all students
@app.get("/students")
def get_students():

    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    cursor.close()

    return students


# Get student by ID
@app.get("/students/{student_id}")
def get_student(student_id: int):

    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM students WHERE id = %s",
        (student_id,)
    )

    student = cursor.fetchone()

    cursor.close()

    if student is None:
        return {"error": "Student not found"}

    return student


# Update student
@app.put("/students/{student_id}")
def update_student(student_id: int, student: StudentCreate):

    cursor = connection.cursor()

    query = """
    UPDATE students
    SET name = %s, email = %s, course = %s
    WHERE id = %s
    """

    values = (
        student.name,
        student.email,
        student.course,
        student_id
    )

    cursor.execute(query, values)

    connection.commit()

    updated_rows = cursor.rowcount

    cursor.close()

    if updated_rows == 0:
        return {"error": "Student not found"}

    return {"message": "Student updated successfully"}


# Delete student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = %s",
        (student_id,)
    )

    connection.commit()

    deleted_rows = cursor.rowcount

    cursor.close()

    if deleted_rows == 0:
        return {"error": "Student not found"}

    return {"message": "Student deleted successfully"}


# Register student with hashed password
@app.post("/register")
def register_student(data: StudentRegister):

    cursor = connection.cursor()

    password = data.password.encode("utf-8")

    hashed_password = bcrypt.hashpw(
        password,
        bcrypt.gensalt()
    )

    query = """
    INSERT INTO students (name, email, course, password)
    VALUES (%s, %s, %s, %s)
    """

    values = (
        data.name,
        data.email,
        data.course,
        hashed_password.decode("utf-8")
    )

    cursor.execute(query, values)

    connection.commit()

    cursor.close()

    return {
        "message": "Student registered successfully"
    }


# Check password
@app.post("/check-password")
def check_password(email: EmailStr, password: str):

    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        "SELECT password FROM students WHERE email = %s",
        (email,)
    )

    student = cursor.fetchone()

    cursor.close()

    if student is None:
        return {"message": "Student not found"}

    entered_password = password.encode("utf-8")

    stored_password = student["password"].encode("utf-8")

    if bcrypt.checkpw(entered_password, stored_password):
        return {"message": "Password matches"}

    return {"message": "Incorrect password"}