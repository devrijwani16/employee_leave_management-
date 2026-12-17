### render : https://employee-leave-management-mn85.onrender.com

# employee_leave CRUD API using FastAPI 

## Project Description
This project is a simple employee_leave CRUD application developed using FastAPI . It allows users to create, display, search, update, and delete employee_leave records.

## Technologies Used
- Python
- FastAPI
- PyMongo
- Pydantic
- Uvicorn

## Project Structure

```text
devopes_int/
│
├── main.py
├── models/
│   └── employee_Model.py
├── routers/
│   └── employee__router.py
├── contollers/
│   └── employee__controller.py
├── README.md
└── requirements.txt
```

## Features
- Create a new employee_leave
- Display all employee_leaves
- Display an employee_leave by ID
- Update employee_leave details
- Delete an employee_leave
- Generate custom employee_leave IDs

## employee_leave Fields
- `id`: employee_leave ID
- `employee_name`: employee name
- `leave_type`:  leave type
- `days`: employee_leave days

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd devopes_int
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
uvicorn main:app --reload
```

## API Documentation

After starting the application, open:

- Swagger UI: http://127.0.0.1:8000/docs

## API Operations

| Method | Operation |
|---|---|
| POST | Create employee_leave |
| GET | Display all employee_leaves |
| GET | Display employee_leave by ID |
| PUT | Update employee_leave |
| DELETE | Delete employee_leave |

Refer to the Swagger UI for the exact endpoint paths.


## Author
dev
