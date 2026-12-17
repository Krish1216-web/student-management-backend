from fastapi import FastAPI
import psycopg2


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
def get_single_student(id: int):

    # sum = id + 2  ==> provide error becasue of 2 without "id: int"(called data-validation)


    print(id)

    cursor = connection.cursor()
    cursor.execute("SELECT * FROM students WHERE id=%s",(id,))
    row = cursor.fetchone()

    cursor.close()

    return {
        "id": row[0],
        "name": row[1],
        "course": row[2]
    }