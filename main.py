from fastapi import FastAPI,HTTPException
import psycopg2
from pydantic import BaseModel

app = FastAPI()

connection = psycopg2.connect(
    host = "localhost",
    port = "5432",
    database = "postgres",
    user = "postgres",
    password = "krish"
)

# called as routes
# hear our browser is client and uvicorn is server becasue it run in our local machine and we can access it through browser
@app.get("/users")
def get_user():
    # if we want to return anything then return data in json format so we are using dictionary
    return {"message": "Welcome to FastAPI!"}

# list of all students
@app.get("/students")   
def get_all_students():
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    print(rows) #[(102, 'Elon', 'React'), (101, 'steve Jobs', 'AI')]

    result = []     # [{"id":102,"name":"Elon"},{"id":101,"name":"steve Jobs"}]

    for row in rows:
        result.append({
            "id": row[0],
            "name": row[1],
            "course": row[2]
        })

    cursor.close()
    return result

@app.get("/students/{id}")
def get_single_student(id: int):    # called data-validation

    # sum = id + 2  ==> provide error becasue of 2 without "id: int"(called data-validation)

    try : 
        print(id)

        cursor = connection.cursor()
        cursor.execute("SELECT * FROM students WHERE id=%s",(id,))  # -> write printf statement like C language structure
        row = cursor.fetchone()

        cursor.close()

        return {
            "id": row[0],
            "name": row[1],
            "course": row[2]
        }
    except:
        cursor.close()
        raise HTTPException(status_code=404,detail="ID Not Found In Database")



# Create student recode

class Student(BaseModel):
    id : int
    name : str 
    course : str

@app.post("/students")
def create_student_record(student: Student):    # contant of body automatically pass in parameter of function
#   |-> we convert paramter into Student class instade of dictionary.
   
    try:
        print(student.id , student.name , student.course)

        cursor = connection.cursor()
        cursor.execute("INSERT INTO students VALUES (%s, %s, %s)",(student.id,student.name,student.course))

        connection.commit() # do it after any change in database

        cursor.close()

        return HTTPException(status_code=200,detail="Student Recoed Seccussfully")
    
    except psycopg2.IntegrityError:
        connection.rollback()
        cursor.close()
        return HTTPException(status_code=400 , detail="ID Already Exist")
        #|-> return ans raise both are valid.


# Update Student Record
@app.put("/students/{id}")
def update_student_recode(id: int , student: Student):    # path is first parameter and body s secodn parameter

    try:
        cursor = connection.cursor()
        cursor.execute("UPDATE students SET id=%s, name=%s, course=%s WHERE id=%s",(student.id, student.name, student.course, id))

        # zero row effected so id is not present in database to modify data.
        if(cursor.rowcount == 0):
            cursor.close()
            raise HTTPException(status_code=404,detail="Invalid ID")

        connection.commit()
        cursor.close()

        raise HTTPException(status_code=200,detail="Record Updated Successfully")

    except psycopg2.IntegrityError:
        raise HTTPException(status_code=400, detail="New ID is Already Exist")