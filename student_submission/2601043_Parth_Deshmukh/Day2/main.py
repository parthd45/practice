from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import mysql.connector

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Welcome to my first API. This is second file"
    }

# Student Model
class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    course: str

# Database Connection
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="college_dbb"
)

print("Database connected successfully")

# Insert Student
@app.post("/student")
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

# Get All Students
@app.get("/student")
def get_students():

    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    cursor.close()

    return students
# Update Student
@app.put("/student/{id}")
def update_student(id: int, data: StudentCreate):

    cursor = connection.cursor()

    query = """
    UPDATE students
    SET name = %s, email = %s, course = %s
    WHERE id = %s
    """

    values = (data.name, data.email, data.course, id)

    cursor.execute(query, values)
    connection.commit()
    cursor.close()

    return {
        "message": "Update query executed successfully"
    }
# Delete Student
@app.delete("/student/{id}")
def delete_student(id: int):

    cursor = connection.cursor()

    query = "DELETE FROM students WHERE id = %s"

    cursor.execute(query, (id,))
    connection.commit()

    deleted = cursor.rowcount
    cursor.close()

    if deleted == 0:
        return {"message": "Student not found"}

    return {
        "message": "Student deleted successfully"
    }