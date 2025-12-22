# Student Management System

A desktop-based Student Management System built with Python and CustomTkinter, designed to manage student records with persistent storage, advanced search, deletion history tracking, and built-in data analysis with visualizations.

This project was initially developed as part of an academic course and later refined to demonstrate strong Python fundamentals, GUI development, data handling, and analytical thinking.

---

## Overview

The system allows users to efficiently manage student information through a graphical user interface. It supports full CRUD operations, maintains a history of deleted records, and provides analytical insights through integrated visualizations.

The project combines backend logic, file handling, validation, and data analysis into a single cohesive application.

---

## Key Features

### Core Management Functionality
- Add, view, update, search, and delete student records
- Persistent storage using CSV-based file handling
- Automatic grade assignment based on student marks
- Input validation and error handling across all operations

### Deletion History Tracking
- Deleted student records are not permanently removed
- All deleted entries are stored in a separate history file
- Ensures traceability and supports recovery logic

### Advanced Search
- Search students by ID or name
- Supports partial name matching
- Handles multiple matches gracefully

---

## Data Analysis and Visualization

The application includes an integrated analytics module implemented using Matplotlib. All charts are rendered directly inside the GUI.

Provided analysis includes:
- Statistical summary (average, highest, and lowest marks)
- Grade distribution using pie and bar charts
- Marks distribution histogram with average marks and pass mark indicators
- Pass and fail rate analysis

---

## GUI Design

- Built using CustomTkinter for a modern interface
- Sidebar-based navigation for improved user experience
- Dark and light mode support
- Responsive layout with scrollable views
- Color-coded grades for readability

---

## Technical Highlights

- Object-oriented design with a centralized application class
- Clear separation between UI components, backend logic, and business rules
- Defensive programming with extensive validation
- File handling with proper encoding and fault tolerance
- Embedded Matplotlib visualizations within the Tkinter interface
- Scalable structure suitable for future extensions

---

## Technologies Used

- Python
- CustomTkinter
- Tkinter
- Matplotlib
- CSV and file handling
- Object-Oriented Programming (OOP)

---

## Project Structure

- students.txt – Active student records
- history.txt – Deleted students history
- main.py – Application source code


---

## Why This Project Matters

This project demonstrates:
- Strong command of Python fundamentals
- Practical GUI development skills
- Real-world data handling and validation
- Ability to integrate analytics into applications
- Understanding of usability and system design

---

## Future Improvements

- Database integration (SQLite or PostgreSQL)
- Exporting reports to CSV or Excel
- Role-based access control
- Authentication system

## How to Run

### Run the Student Management System

1. Open the project folder:
```bash
cd Student-Management-System

python -m venv venv
venv\Scripts\activate

pip install -r SMS\ Requirements.txt

python code.py
