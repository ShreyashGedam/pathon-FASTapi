from typing import Optional
import sqlite3

from fastapi import FastAPI, Path
from pydantic import BaseModel

app = FastAPI()

def get_db_connection():
    conn = sqlite3.connect('students.db')
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            grade TEXT NOT NULL
        )
    ''')
    
    cursor = conn.execute('SELECT COUNT(*) FROM students')
    if cursor.fetchone()[0] == 0:
        conn.execute('INSERT INTO students (id, name, age, grade) VALUES (?, ?, ?, ?)',
                     (1, "John Doe", 20, "A"))
        conn.execute('INSERT INTO students (id, name, age, grade) VALUES (?, ?, ?, ?)',
                     (2, "Jane Smith", 22, "B"))
        conn.commit()
    conn.close()

init_db()

class Student(BaseModel):
    name: str
    age: int
    grade: str
    
class UpdateStudent(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    grade: Optional[str] = None    

@app.get("/")
def index():
    return {"name": "First Data API"}

@app.get("/students")
def get_all_students():
    conn = get_db_connection()
    students = conn.execute('SELECT * FROM students').fetchall()
    conn.close()
    
    return {"students": students}

@app.get("/students/{student_id}")
def get_student(student_id: int = Path(..., description="The ID of the student to retrieve")):
    conn = get_db_connection()
    student = conn.execute('SELECT * FROM students WHERE id = ?', (student_id,)).fetchone()
    conn.close()
    
    if student:
        return {"id": student["id"], "name": student["name"], "age": student["age"], "grade": student["grade"]}
    return {"error": "Student not found"}

@app.get("/get-student-byname")
def get_student_by_name(*, name: Optional[str] = None, age: Optional[int] = None):
    if name is None:
        return {"error": "Name query parameter is required"}
    
    conn = get_db_connection()
    if age is None:
        student = conn.execute('SELECT * FROM students WHERE LOWER(name) = LOWER(?)', (name,)).fetchone()
    else:
        student = conn.execute('SELECT * FROM students WHERE LOWER(name) = LOWER(?) AND age = ?', (name, age)).fetchone()
    conn.close()
    
    if student:
        return {"id": student["id"], "name": student["name"], "age": student["age"], "grade": student["grade"]}
    return {"error": "Student not found"}

@app.post("/students/{student_id}")
def create_student(student_id: int, student: Student):
    conn = get_db_connection()
    existing = conn.execute('SELECT * FROM students WHERE id = ?', (student_id,)).fetchone()
    
    if existing:
        conn.close()
        return {"error": "Student ID already exists"}
    
    conn.execute('INSERT INTO students (id, name, age, grade) VALUES (?, ?, ?, ?)',
                 (student_id, student.name, student.age, student.grade))
    conn.commit()
    conn.close()
    
    return {"message": "Student created successfully", "student": student}

@app.put("/students/{student_id}")
def update_student(student_id: int, student: UpdateStudent):
    conn = get_db_connection()
    existing = conn.execute('SELECT * FROM students WHERE id = ?', (student_id,)).fetchone()
    
    if not existing:
        conn.close()
        return {"error": "Student not found"}
    
    update_fields = []
    update_values = []
    
    if student.name is not None:
        update_fields.append("name = ?")
        update_values.append(student.name)
    if student.age is not None:
        update_fields.append("age = ?")
        update_values.append(student.age)
    if student.grade is not None:
        update_fields.append("grade = ?")
        update_values.append(student.grade)
    
    if update_fields:
        update_values.append(student_id)
        query = f"UPDATE students SET {', '.join(update_fields)} WHERE id = ?"
        conn.execute(query, update_values)
        conn.commit()
    
    updated = conn.execute('SELECT * FROM students WHERE id = ?', (student_id,)).fetchone()
    conn.close()
    
    return {"message": "Student updated successfully", "student": {
        "id": updated["id"],
        "name": updated["name"],
        "age": updated["age"],
        "grade": updated["grade"]
    }}