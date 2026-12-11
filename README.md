# Smart Expense Tracker

## 1. Project Overview

Smart Expense Tracker is a web-based expense management application developed using Python, Streamlit and SQLite. It helps users record, view and analyze their daily expenses.

## 2. Technologies Used

- Python
- Streamlit
- SQLite
- Git and GitHub
- Python Virtual Environment

## 3. Features

- Add expenses with name, amount, category and date.
- Store expense records in an SQLite database.
- View all recorded expenses.
- Calculate total expenses.
- Identify the highest individual expense.
- Display category-wise expense summaries.
- Display expense statistics on a dashboard.

## 4. Expense Categories

- Food
- Travel
- Education
- Entertainment
- Shopping
- Others

## 5.Project Structure
Smart_Expense_Tracker/
│
├── .venv/
├── screenshots/
│   ├── 01_database_created.png
│   ├── 02_expense_records.png
│   ├── 03_total_expense.png
│   ├── 04_highest_expense.png
│   ├── 05_category_summary.png
│   └── (application screenshots)
│
├── documentation/
│   └── Project_Report.md
│
├── app.py
├── database.py
├── expenses.db
├── prompts.md
├── requirements.txt
├── README.md
└── .gitignore
```



## 6. Installation and Execution

### Step 1: Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 2: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 3: Run the application

```bash
python -m streamlit run app.py
```

The application will open in your web browser.

## 7. Database

The application uses SQLite with a database named `expenses.db`.

The `expenses` table contains:

- expense_id
- expense_name
- amount
- category
- expense_date

## 8. Screenshots

The screenshots folder contains evidence of:

- Database creation
- Dashboard overview
- Expense addition and success message
- Viewing expense records
- Total expense calculation
- Highest expense
- Category-wise expense summary


## 9. Prompt Engineering

The prompts used during requirement analysis, database design, application development and improvement are documented in `prompts.md`.

## 10. Conclusion

The Smart Expense Tracker demonstrates the integration of Python, Streamlit and SQLite to develop a functional expense management application. It provides expense recording, retrieval and analysis through a simple dashboard.