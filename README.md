# Candidate Management System (Python + SQLite)

## Overview

The **Candidate Management System** is a console-based Python application that manages candidate records for a recruitment process. It uses **SQLite** as the backend database and allows users to perform CRUD (Create, Read, Update, Delete) operations while automatically calculating candidate results and rankings.

This project demonstrates fundamental concepts of Python programming, database management, and SQL operations.

---

## Features

* Add new candidate records
* Display all candidates with ranking
* Update candidate details and marks
* Delete candidate records
* Automatic total marks calculation
* Automatic selection/rejection status
* Automatic candidate ranking based on total marks
* SQLite database integration

---

## Technologies Used

* **Python 3**
* **SQLite3**
* SQL (DDL & DML)

---

## Database Schema

### Table: `candidate`

| Column Name           | Data Type           | Description                  |
| --------------------- | ------------------- | ---------------------------- |
| id                    | INTEGER PRIMARY KEY | Unique Candidate ID          |
| student_name          | TEXT                | Candidate Name               |
| college_name          | TEXT                | College Name                 |
| round1marks           | REAL                | Round 1 Marks (0–10)         |
| round2marks           | REAL                | Round 2 Marks (0–10)         |
| round3marks           | REAL                | Round 3 Marks (0–10)         |
| technical_round_marks | REAL                | Technical Round Marks (0–20) |
| total_marks           | REAL                | Total Marks (Out of 50)      |
| result                | TEXT                | Selected / Rejected          |
| rank                  | INTEGER             | Candidate Rank               |

---

## Selection Criteria

* Total Marks = Round1 + Round2 + Round3 + Technical Round
* **Selected:** Total Marks ≥ 35
* **Rejected:** Total Marks < 35

---

## Ranking Logic

Candidates are ranked automatically in descending order of total marks.

Example:

| Name        | Total | Rank |
| ----------- | ----: | ---: |
| Candidate A |    46 |    1 |
| Candidate B |    43 |    2 |
| Candidate C |    43 |    2 |
| Candidate D |    39 |    4 |

---

## Project Structure

```text
Candidate-Management-System/
│
├── candidate.py          # Main application
├── candidate.db          # SQLite database (generated automatically)
└── README.md
```

---

## How to Run

### Clone the repository

```bash
git clone https://github.com/yourusername/Candidate-Management-System.git
```

### Navigate to the project folder

```bash
cd Candidate-Management-System
```

### Run the application

```bash
python candidate.py
```

---

## Menu

```text
==== MENU ====

1. Add Candidate
2. Display Candidate
3. Update Candidate
4. Delete Candidate
5. Exit
```

---

## Sample Output

```text
==== MENU ====

1. Add Candidate
2. Display Candidate
3. Update Candidate
4. Delete Candidate
5. Exit

Enter Choice: 1

Student Name: Rahul
College Name: ABC College
Round1 Marks: 8
Round2 Marks: 9
Round3 Marks: 7
Technical Marks: 18

Record Inserted
```

---

## Skills Demonstrated

* Python Programming
* Functions
* Loops and Conditional Statements
* Input Validation
* SQLite Database Connectivity
* SQL Queries

  * CREATE TABLE
  * INSERT
  * SELECT
  * UPDATE
  * DELETE
* Ranking Algorithm
* CRUD Operations

---

## Future Enhancements

* Graphical User Interface (Tkinter)
* Search Candidate by Name or ID
* Export records to Excel/CSV
* Authentication (Admin Login)
* Report Generation
* Candidate Filtering and Sorting

---

## Note

This project was developed as a practice application to strengthen Python programming and SQLite database concepts. It demonstrates database integration, CRUD operations, ranking logic, and basic data validation in a command-line environment.
