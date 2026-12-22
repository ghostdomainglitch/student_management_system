# Student Management System

A command-line Student Management System built with Python. It allows users to register, view, search, update, and delete student records. Student information is stored locally using JSON file storage.

## Features

- Register new students.
- View all registered students.
- Search for students by name.
- Update student course and age.
- Delete student records.
- Validate age inputs.
- Save and load student records using JSON.
- Automated tests using Python's `unittest` framework.

## Technologies Used

- Python 3
- JSON
- unittest
- Git and GitHub

## Requirements

- Python 3 installed on your computer.

## How to Run

1. Clone this repository:

   ```bash
   git clone https://github.com/ghostdomainglitch/student_management_system.git
   ```

2. Navigate into the project directory:

   ```bash
   cd student_management_system
   ```

3. Run the application:

   ```bash
   python main.py
   ```

## Running Tests

Run the following command from the project root directory:

```bash
python -m unittest discover -s tests -v
```

The test suite covers:

- Student search operations.
- Case-insensitive searching.
- Empty searches and extra spaces.
- Student registration.
- Invalid age handling.
- Multiple student registrations.
- Student updates.
- Student deletion.
- Successful and unsuccessful operations.

## Data Storage

Student records are stored in `students.json`. The application automatically loads existing records when it starts and saves changes when students are registered, updated, or deleted.

## Project Status

Completed beginner Python portfolio project with CRUD functionality, JSON persistence, modular code organization, input validation, and automated testing using `unittest`.

Future improvements may include database integration, a graphical interface, and additional test coverage.