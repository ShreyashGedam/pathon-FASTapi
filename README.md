# Student Management API (FastAPI + SQLite)

A simple REST API built with FastAPI and SQLite to manage student records.

## Features

- Create and initialize a local SQLite database automatically
- List all students
- Get student by ID
- Search student by name (and optional age)
- Create a new student
- Update existing student fields partially

## Tech Stack

- Python
- FastAPI
- Uvicorn
- Pydantic
- SQLite

## Project Structure

~~~text
.
├── main.py
├── students.db
└── README.md
~~~

## Requirements

- Python 3.9+
- pip

## Installation

1. Clone the repository:

~~~bash
git clone <your-repo-url>
cd pathon-FASTapi
~~~

2. (Optional but recommended) Create and activate a virtual environment:

### Windows (PowerShell)

~~~powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
~~~

3. Install dependencies:

~~~bash
pip install fastapi uvicorn pydantic
~~~

## Run the API

~~~bash
uvicorn main:app --reload
~~~

If uvicorn is not recognized:

~~~bash
python -m uvicorn main:app --reload
~~~

Server will run at:

- http://127.0.0.1:8000
- Swagger docs: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

### 1) Health / Welcome

- Method: GET
- Route: /

Response example:

~~~json
{
  "name": "First Data API"
}
~~~

### 2) Get all students

- Method: GET
- Route: /students

### 3) Get student by ID

- Method: GET
- Route: /students/{student_id}

Example:

~~~http
GET /students/1
~~~

### 4) Get student by name (and optional age)

- Method: GET
- Route: /get-student-byname
- Query params:
  - name (required)
  - age (optional)

Examples:

~~~http
GET /get-student-byname?name=John%20Doe
GET /get-student-byname?name=John%20Doe&age=20
~~~

### 5) Create student

- Method: POST
- Route: /students/{student_id}
- Body:

~~~json
{
  "name": "Alice",
  "age": 21,
  "grade": "A"
}
~~~

Example:

~~~http
POST /students/3
Content-Type: application/json

{
  "name": "Alice",
  "age": 21,
  "grade": "A"
}
~~~

### 6) Update student

- Method: PUT
- Route: /students/{student_id}
- Body fields are optional (name, age, grade)

Example:

~~~http
PUT /students/3
Content-Type: application/json

{
  "grade": "A+"
}
~~~

## Notes

- The database file students.db is created automatically when the app starts.
- Two sample students are inserted only if the table is empty.

## Troubleshooting

- If dependencies fail to install, upgrade pip:

~~~bash
python -m pip install --upgrade pip
~~~

- If PowerShell blocks venv activation, run:

~~~powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
~~~

## License

Add your preferred license here (MIT, Apache-2.0, etc.).
