from fastapi import FastAPI
app = FastAPI()

@app.get('/')
def greet():
    return{
        "message" : "Welcome to my first FastAPI assignment"
    }

@app.get('/about')
def about():
    return{
        "student_name": "Avleen Kour",
        "course": "FastAPI",
        "topic": "First API Assignment",
        "status": "Learning"
    }


@app.get('/trainer')
def trainer():
    return{
        "name": "Hemanth Sir",
        "role": "Trainer",
        "subject": "FastAPI"
    }


@app.get('/courses')
def courses():
    return[{
        "id": 1,
        "name": "Python Basics",
        "duration": "1 week"
    },
    {
        "id": 2,
        "name": "FastAPI",
        "duration": "2 weeks"
    },
    {
        "id": 3,
        "name": "SQL Basics",
        "duration": "1 week"
    }
    ]


@app.get('/students')
def students():
    return [{
        "id": 1,
        "name": "Akhil",
        "course": "Python",
        "city": "Hyderabad"
    },
    {
        "id": 2,
        "name": "Sai",
        "course": "FastAPI",
        "city": "Vijayawada"
    }
    ]


@app.get('/college')
def college():
    return{
        "college_name": "MIET",
        "location": "Jammu",
        "department": "Computer Science",
        "current_module": "FastAPI Basics"
    }


@app.get('/technologies')
def technologies():
    return[                      
        "Python",
        "FastAPI",
        "JSON",
        "HTTP",
        "REST API"
    ]


@app.get('/students/{student_id}')
def get_student_by_id(student_id:int):
    return{
        "student_id" : student_id,
        "name" : "Avleen Kour",
        "message" : "Learning Dynamic URLs"
    }


@app.get('/courses/{course_id}')
def get_course_by_id(course_id : str):
    return{
        "course_id" : course_id,
        "message" : "Learning Dynamic URLs, now for courses"
    }


@app.get('/book/{book_id}/author/{author_id}')
def books(book_id : int, author_id : int):
    return{
        "book" : "Metamorphosis",
        "book_id" : book_id,
        "author" : "Franz Kafka",
        "author_id" : author_id
    }


@app.get('/student/{student_id}/course/{course_name}')
def get_students(student_id : int, course_name : str):
    return{
        "student" : "Avleen Kour",
        "student_id" : student_id,
        "course_id" : 01,
        "course_name" : course_name
    }