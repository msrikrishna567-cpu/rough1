from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector

app = FastAPI()

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="madara07",
        database="link",
        port=3306
    )

class Student(BaseModel):
    name: str
    age: int
    dept:str

@app.post("/connect")
def insert_student(student: Student):
    db = get_db()
    cursor = db.cursor()

    sql = "INSERT INTO connect (name, age,dept) VALUES (%s,%s, %s)"
    cursor.execute(sql, (student.name, student.age,student.dept))
    db.commit()

    cursor.close()
    db.close()

    return {"message": "Student added"}

@app.get("/connect")
def view_students():
    db = get_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM connect")
    data = cursor.fetchall()

    cursor.close()
    db.close()

    return data
class Update(BaseModel):
    age: int
    dept: str

@app.put("/connect/{name}")
def update_student(name: str,detail:Update):
    db = get_db()
    cursor = db.cursor()

    cursor.execute(
        "UPDATE connect SET age = %s,dept=%s WHERE name = %s",
        (detail.age, detail.dept,name)
    )
    db.commit()

    cursor.close()
    db.close()

    return {"message": "Student updated"}
@app.delete("/connect/{name}")
def delete_student(name: str):
    db = get_db()
    cursor = db.cursor()

    cursor.execute("DELETE FROM connect WHERE name = %s", (name,))
    db.commit()

    cursor.close()
    db.close()

    return {"message": "Student deleted"}