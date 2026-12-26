# AccuKnox - AI Security Engineer Trainee Assignment

This repository contains my solutions for the AccuKnox AI Security Engineer Trainee take-home assignment.

## Problem Statement 1 - Python and Database Tasks

### 1. Books API to SQLite
- Fetches book information using the Open Library API.
- Stores book details in an SQLite database.
- Displays the stored records.

File: `problem1_books_api.py`

### 2. Student Score Analysis
- Fetches student scores using a REST API.
- Calculates individual and subject averages.
- Displays the top and lowest-performing students.
- Generates a bar chart of subject averages.

File: `problem1_student_scores.py`

### 3. CSV to SQLite
- Reads user information from a CSV file.
- Validates basic name and email fields.
- Stores valid records in SQLite.
- Handles duplicate email addresses.

Files:
- `problem1_csv_to_sqlite.py`
- `users.csv`

## Requirements

- Python 3.12+
- Requests
- Matplotlib

## Installation

Install the required packages:

```bash
pip install requests matplotlib
```

## How to Run

Run each script separately:

```bash
python problem1_books_api.py
python problem1_student_scores.py
python problem1_csv_to_sqlite.py
```

The scripts use SQLite databases, which are created automatically when the corresponding scripts run.

## Technologies Used

- Python
- REST APIs
- SQLite
- CSV
- Requests
- Matplotlib

## Problem Statements 2 and 3

The remaining assignment responses and project explanation are provided in the final assignment document.
