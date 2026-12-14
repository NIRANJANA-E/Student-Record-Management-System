# Student Record Management System
**Codomax Digital Solutions – Python Programming Internship | Module 02**

## Overview
A menu-driven Python project to perform CRUD operations (Create, Read, Update, Delete) on student records. It stores data in CSV or JSON format.

## Concepts covered
- Functions, parameters and return values
- Lambda functions and list comprehensions
- CSV and JSON file handling
- Exception handling and input validation
- Student record CRUD operations
- Virtual environment setup

## Files
- `student_record.py` – main application
- `data/students.csv` – CSV storage
- `data/students.json` – JSON storage
- `requirements.txt` – dependencies (none; standard library only)

## Run the project
Install Python 3.8 or later. Open this folder in VS Code or a terminal and run:
```bash
python student_record.py
```
Choose CSV or JSON, then use the menu. On some systems use `python3` instead of `python`.

## Optional virtual environment
Windows:
```bash
python -m venv venv
venv\Scripts\activate
```
macOS/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```
Exit with `deactivate`.

## Test checklist
1. Add a student with a new ID.
2. Try adding the same ID again.
3. View all records.
4. Search for an existing and a missing ID.
5. Update course/email.
6. Delete a record.
7. Repeat with both CSV and JSON.
8. Try an invalid age and invalid menu choice.

## Example
```text
Storage (1 CSV / 2 JSON): 1
Choice: 1
Student ID: S101
Name: Anu
Age: 19
Course: AI and Data Science
Email: anu@example.com
Student added successfully.
```

The example is sample data. Run and test the program yourself before submitting.
