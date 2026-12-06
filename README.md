
# Python Flask Employee REST API

## Project Overview
A RESTful web application developed using Python Flask and SQLAlchemy to manage employee records. The application provides API endpoints to create, retrieve, and delete employee information.

## Technologies Used
- Python 3
- Flask
- Flask-SQLAlchemy
- SQLite
- REST API

## Features
- Add new employee records
- Retrieve all employees
- Retrieve employee details by ID
- Delete employee records
- Input validation
- Duplicate email handling

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /employees | Add employee |
| GET | /employees | Get all employees |
| GET | /employees/{id} | Get employee by ID |
| DELETE | /employees/{id} | Delete employee |

## Installation

1. Clone the repository.
2. Install dependencies:

pip install -r requirements.txt

3. Run the application:

python app.py

4. Access the API at:

http://127.0.0.1:5000

## Database
SQLite database is used to store employee records. SQLAlchemy manages database operations.

## Author
Python Developer Fresher
