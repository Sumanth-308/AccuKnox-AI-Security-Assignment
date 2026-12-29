<div align="center">

# AccuKnox | AI Security Engineer Trainee

### Technical Take-Home Assignment

**Python · REST APIs · SQLite · Data Analysis · AI/ML · LLM Architecture**

<br>

[![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Matplotlib](https://img.shields.io/badge/Visualization-Matplotlib-11557C)](https://matplotlib.org/)
[![Status](https://img.shields.io/badge/Status-Completed-2EA44F)](#)

<br>

**Submitted by Guthi Sumanth**

</div>

---

## 📄 Assignment Document

<div align="center">

### Complete Assignment

The detailed solutions, explanations, assumptions and project discussion are available in the assignment document.

**[📥 View Completed Assignment (PDF)](Guthi_Sumanth_AccuKnox_Assignment.pdf)**

</div>

---

## Overview

This repository contains my solutions to the AccuKnox AI Security Engineer Trainee take-home assignment.

The work is organized into three problem statements covering Python programming, database operations, AI/ML concepts and a software project demonstrating practical engineering and security considerations.

| Problem Statement | Focus Area | Deliverables |
|:---|:---|:---|
| **01** | Python & Database Operations | Three Python scripts, SQLite databases and data visualization |
| **02** | AI, ML & LLM Concepts | Self-assessment, chatbot architecture and vector database selection |
| **03** | Project & Security Engineering | TestPilot AI project and technical challenges |

---

## 01 · Python Programming & Database Operations

### Task 1 - REST API to SQLite

**File:** `problem1_books_api.py`

- Retrieves book information using the Open Library Search API.
- Extracts titles, authors and publication years.
- Stores records in an SQLite database.
- Handles missing values and API errors.
- Uses parameterized SQL queries.

### Task 2 - Student Score Analysis

**File:** `problem1_student_scores.py`

- Retrieves examination scores through a REST API.
- Processes 2,000 student records.
- Calculates individual and subject-wise averages.
- Identifies the top five and lowest five students.
- Generates a subject-wise bar chart using Matplotlib.

**Execution Results**

| Metric | Result |
|:---|---:|
| Student records processed | 2,000 |
| Invalid records skipped | 0 |
| Overall class average | 80.98 |
| Subjects analyzed | 7 |

**Generated Visualization**

<div align="center">

![Student Subject Averages](student_subject_averages.png)

*Average student scores across seven subjects.*

</div>

### Task 3 - CSV to SQLite

**File:** `problem1_csv_to_sqlite.py`

- Reads user information using Python's CSV module.
- Validates names and email addresses.
- Stores valid records in SQLite.
- Handles duplicate entries using a unique email constraint.
- Uses parameterized SQL queries.

### Task 4 - Most Complex Python Code

**File:** [TestPilot AI - backend/scanner.py](https://github.com/Sumanth-308/TestPilot-AI/blob/master/backend/scanner.py)

- Dynamically inspects website DOM structures, identifies interactive elements and collects information to support automated test generation.

### Task 5 - Most Complex Database Code

**File:** [TestPilot AI - backend/main.py](https://github.com/Sumanth-308/TestPilot-AI/blob/master/backend/main.py)

- Implements the FastAPI backend and handles database operations, including storing and retrieving project and scan information using SQLite.

---

## 02 · AI, ML, LLMs & Vector Databases

The assignment document covers the following areas:

**Self-Assessment**
- Machine Learning
- Deep Learning
- Artificial Intelligence
- Large Language Models

**LLM Chatbot Architecture**

A high-level architecture covering:
- Client and API layer
- Conversation memory
- Retrieval-Augmented Generation (RAG)
- Prompt assembly
- LLM integration
- Output handling and security guardrails
- Logging and evaluation

**Vector Database Selection**

Selected: **ChromaDB**

A hypothetical employee-assistance chatbot demonstrates how embeddings, similarity search and RAG can be used to retrieve relevant information from internal company documents.

---

## 03 · Project Showcase - TestPilot AI

<div align="center">

### TestPilot AI

**AI-Powered Software Testing Platform**

[![GitHub](https://img.shields.io/badge/GitHub-Source_Code-181717?logo=github)](https://github.com/Sumanth-308/TestPilot-AI)
[![Live Demo](https://img.shields.io/badge/Live-Demo-2EA44F?logo=vercel&logoColor=white)](https://test-pilot-ai-nine.vercel.app/)

</div>

TestPilot AI is a web-based software testing platform designed to inspect web applications, identify interactive elements and support automated testing workflows.

**Technology Stack**

| Component | Technologies |
|:---|:---|
| Frontend | React, TypeScript, Vite, Tailwind CSS |
| Backend | Python, FastAPI |
| Database | SQLite |
| Browser Automation | Playwright |

**Key Engineering Challenges**

1. **SSRF Prevention:** Accepting user-provided URLs introduced a security risk because the server could potentially access internal network resources. Implementing URL validation and blocking internal IP addresses was important to prevent Server-Side Request Forgery (SSRF).

2. **Dynamic Website Inspection:** The scanner needed to inspect unfamiliar websites without depending on predefined selectors. It had to examine the DOM dynamically, identify interactive elements and generate relevant test cases while handling changes in page structure.

3. **Test Isolation and Failure Analysis:** Each test needed an isolated browser context to prevent one execution from affecting another. Additionally, failures had to be traced to the specific step that caused them rather than reported as generic errors.

---

## Repository Structure

```text
AccuKnox-AI-Security-Assignment/
│
├── README.md
├── Guthi_Sumanth_AccuKnox_Assignment.pdf
│
├── problem1_books_api.py
├── problem1_student_scores.py
├── problem1_csv_to_sqlite.py
│
├── users.csv
├── books.db
├── users.db
│
└── student_subject_averages.png
```

---

## Run Locally

### Prerequisites

- Python 3.10+
- pip
- Internet connection for REST API requests

### 1. Clone the Repository

```bash
git clone https://github.com/Sumanth-308/AccuKnox-AI-Security-Assignment.git
cd AccuKnox-AI-Security-Assignment
```

### 2. Create and Activate a Virtual Environment

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install requests matplotlib
```

### 4. Execute the Scripts

```bash
python problem1_books_api.py
python problem1_student_scores.py
python problem1_csv_to_sqlite.py
```

The scripts create or update their respective SQLite databases. The student analysis script also generates the visualization.

---

## Key Takeaways

- REST API integration and JSON data processing.
- Data validation and error handling in Python.
- Relational database operations using SQLite.
- SQL query parameterization and duplicate handling.
- Statistical analysis and data visualization.
- LLM chatbot architecture and RAG concepts.
- Vector embeddings and semantic similarity search.
- Web application security considerations, including SSRF.

---

<div align="center">

**Guthi Sumanth**  
*B.Tech - Computer Science & Engineering (Cybersecurity)*

**AccuKnox | AI Security Engineer Trainee Assignment**

</div>
