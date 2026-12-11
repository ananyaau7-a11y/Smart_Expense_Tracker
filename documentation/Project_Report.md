# SMART EXPENSE TRACKER
## Project Report

**Technology Stack:** Python, Streamlit, SQLite

---

## 1. Problem Statement

Managing daily expenses manually can be difficult and time-consuming. Users may find it challenging to maintain records, calculate total spending and understand how their money is distributed across different categories.

The Smart Expense Tracker is developed to provide a simple digital solution for recording, storing and analyzing expenses. It uses Python, Streamlit and SQLite to provide an interactive interface and persistent database storage.

## 2. Features Implemented

The application implements the following features:

### 2.1 Add Expense
- Allows users to enter expense name, amount, category and date.
- Validates the entered information.
- Stores expense records in the SQLite database.
- Displays a success message after insertion.

### 2.2 View Expenses
- Retrieves all saved expense records.
- Displays expense ID, name, amount, category and date.

### 2.3 Total Expense
- Calculates the total amount spent using an SQL aggregate query.
- Displays the total spending on the dashboard.

### 2.4 Highest Expense
- Identifies the highest individual expense.
- Displays its name, amount, category and date.

### 2.5 Category-wise Summary
- Groups expenses according to their categories.
- Calculates the total spending for each category using SQL GROUP BY.
- Displays category-wise spending with progress indicators.

## 3. Database Design

The application uses SQLite for persistent data storage.

**Database Name:** expenses.db

**Table Name:** expenses

| Column | Data Type | Description |
|---|---|---|
| expense_id | INTEGER | Primary key, auto-increment |
| expense_name | TEXT | Name of the expense |
| amount | REAL | Expense amount |
| category | TEXT | Expense category |
| expense_date | TEXT | Date of expense |

### Categories

1. Food
2. Travel
3. Education
4. Entertainment
5. Shopping
6. Others

### Database Operations

- CREATE TABLE IF NOT EXISTS is used to create the expenses table.
- INSERT INTO is used to store expense records.
- SELECT is used to retrieve expenses.
- SUM() is used to calculate total spending.
- ORDER BY and LIMIT are used to identify the highest expense.
- GROUP BY is used to calculate category-wise spending.

## 4. Screenshots

The following screenshots demonstrate the database operations, application interface, and successful testing of all major features.

### Mandatory Screenshots

1. **Database creation:** `screenshots/01_database_created.png`
2. **Expense added successfully:** `screenshots/app_04_expense_added_successfully.png`
3. **View expenses:** `screenshots/app_05_view_expenses.png`
4. **Total expense calculation:** `screenshots/03_total_expense.png`
5. **Category-wise summary:** `screenshots/05_category_summary.png`

### Additional Screenshots

6. Dashboard top – `screenshots/app_01_dashboard_top.png`
7. Dashboard bottom – `screenshots/app_02_dashboard_bottom.png`
8. Add expense form – `screenshots/app_03_add_expense_form.png`
9. Expense records in database – `screenshots/02_expense_records.png`
10. Highest expense calculation – `screenshots/04_highest_expense.png`
11. Category summary top – `screenshots/app_07_category_summary_top.png`
12. Category summary bottom – `screenshots/app_06_category_summary_bottom.png`

These screenshots provide visual evidence of database creation, data insertion, retrieval, calculations, and application functionality.

Additional screenshots may be included for pages that require scrolling.

## 5. Prompts Used

AI assistance was used during the following development stages:

- Requirement analysis and specification.
- Database design and SQL operations.
- Streamlit application development.
- User interface improvement.
- Input validation and database reliability improvement.

The prompts and improvement details are documented in `prompts.md`.

## 6. Testing Performed

The following tests were performed:

| Test Case | Expected Result | Status |
|---|---|---|
| Database initialization | Database and table created | Passed |
| Add valid expense | Expense saved successfully | Passed |
| Empty expense name | Validation error displayed | Passed |
| Negative amount | Validation error displayed | Passed |
| View expenses | All records retrieved | Passed |
| Total expense | Correct total calculated | Passed |
| Highest expense | Highest record retrieved | Passed |
| Category summary | Correct category totals displayed | Passed |

### Sample Testing Results

- Total expenses: ₹2,045.00
- Highest expense: T-Shirt – ₹600.00
- Food: ₹495.00
- Travel: ₹500.00
- Education: ₹200.00
- Entertainment: ₹250.00
- Shopping: ₹600.00

*These values represent the database results at the time of testing.*

## 7. Learning Outcomes

Through this project, the following concepts were learned:

- Developing applications using Python and Streamlit.
- Creating and managing SQLite databases.
- Performing CRUD-related database operations.
- Writing SQL queries using SUM(), GROUP BY and ORDER BY.
- Implementing input validation and error handling.
- Integrating a Python application with a relational database.
- Using AI prompts for requirement analysis, code generation and improvement.
- Testing and documenting a software application.

## Conclusion

The Smart Expense Tracker successfully demonstrates how Python, Streamlit and SQLite can be integrated to build a functional expense management application. It provides expense recording, retrieval and analysis through a user-friendly interface.