# Smart Expense Tracker – AI Prompt Log

## Prompt 1 – Requirement Analysis

I want to develop a Smart Expense Tracker application for college students.

The application must be developed using Python, Streamlit and SQLite.

Analyze the following requirements and generate a detailed Software Requirements Specification (SRS).

Functional requirements:
1. Add expenses with expense name, amount, category and date.
2. Store expense records in an SQLite database named expenses.db.
3. View all expenses stored in the database.
4. Calculate and display total expenses.
5. Identify and display the highest individual expense.
6. Generate a category-wise expense summary.

Categories:
Food, Travel, Education, Entertainment, Shopping and Others.

Database requirements:
Create a table named expenses with:
- expense_id
- expense_name
- amount
- category
- expense_date

Also include:
- Functional requirements
- Non-functional requirements
- Input validation requirements
- Database requirements
- Expected application workflow
- Testing requirements

Do not generate any code yet. Focus only on requirement analysis and ensure all requirements are suitable for a 150-minute AI-assisted software engineering assessment.

---
## Prompt 2 – Database Design

Design an SQLite database for a Smart Expense Tracker application using Python.

Database name: expenses.db

Table name: expenses

Required columns:
1. expense_id – INTEGER PRIMARY KEY AUTOINCREMENT
2. expense_name – TEXT NOT NULL
3. amount – REAL NOT NULL
4. category – TEXT NOT NULL
5. expense_date – TEXT NOT NULL

Requirements:
- Define appropriate constraints for all columns.
- Ensure amount is greater than zero.
- Restrict category to Food, Travel, Education, Entertainment, Shopping and Others.
- Use a suitable date format for storing expense dates.
- Explain the purpose of each column.
- Provide the SQL CREATE TABLE statement.
- Explain how Python's sqlite3 module can connect to the database, insert records, retrieve records and calculate expense statistics.

Do not generate the complete Streamlit application yet. Focus only on database design and SQLite operations.

## Prompt 3 – Application Development

Develop a complete Smart Expense Tracker web application using Python, Streamlit and SQLite.

Use the existing database.py module and expenses.db database.

The application must implement all the following features:

1. ADD EXPENSE:
   - Provide input fields for expense name, amount, category and date.
   - Use the six predefined categories.
   - Validate all inputs.
   - Save expenses into SQLite.
   - Display a success message after insertion.

2. VIEW EXPENSES:
   - Retrieve all expenses from SQLite.
   - Display expense ID, name, amount, category and date in a clean table.

3. TOTAL EXPENSE:
   - Calculate the total spending using the database.
   - Display it prominently in the dashboard.

4. HIGHEST EXPENSE:
   - Retrieve the highest individual expense from SQLite.
   - Display its name, amount and category.

5. CATEGORY SUMMARY:
   - Calculate total spending for each category using SQL GROUP BY.
   - Display the results clearly.

Design requirements:
- Use Streamlit.
- Create a clean and professional dashboard.
- Use a sidebar for navigation.
- Include a dashboard overview.
- Use Streamlit metric cards where appropriate.
- Use charts for category-wise spending.
- Format currency in Indian Rupees (₹).
- Make the interface easy for college students to use.

Technical requirements:
- Use the existing database.py functions wherever possible.
- Do not create a second database.
- Use proper error handling and input validation.
- Ensure that the application refreshes its displayed data after adding an expense.
- Do not use pandas because it is not required for this project.
- Keep database operations separate from the user interface.

Provide the complete app.py code, explain how to run it, and ensure that all five functional requirements work correctly.

## Improvement Prompts

## Improvement Prompt 1 – UI and User Experience

Review the existing Smart Expense Tracker Streamlit application.

Improve its user interface by:
- Making the dashboard more professional.
- Improving navigation and layout.
- Using consistent spacing and formatting.
- Making expense statistics easier to understand.
- Ensuring the interface remains responsive.

Do not remove or break any existing functionality.

## Improvement Prompt 2 – Validation and Reliability

Review the existing application and database code.

Improve:
- Input validation.
- Error handling.
- Database connection reliability.
- Handling of empty database records.
- Successful expense insertion feedback.

Ensure all five functional requirements continue working correctly.

## Improvement Implementation and Testing

### Improvement 1 – UI Enhancement

**Changes implemented:**
- Improved dashboard layout and spacing.
- Added a consistent green visual theme.
- Enhanced metric cards and section presentation.
- Improved sidebar navigation.
- Added bordered sections for better readability.
- Improved the presentation of category-wise spending.

**Testing performed:**
- Dashboard displayed expense statistics correctly.
- Add Expense page worked correctly.
- View Expenses displayed saved records.
- Total expense updated after adding records.
- Category Summary displayed the correct amounts.

**Result:** Successful.

### Improvement 2 – Database Reliability and Validation

**Changes implemented:**
- Added reliable database connection handling.
- Added transaction management with commit and rollback.
- Improved expense input validation.
- Added validation for empty names, invalid amounts, categories and dates.
- Used COALESCE to handle empty database totals safely.
- Improved database operation error handling.

**Testing performed:**
- Database initialization test.
- Expense retrieval test.
- Total expense calculation test.
- Highest expense retrieval test.
- Category-wise summary test.
- Invalid empty expense name test.
- Negative amount validation test.

**Result:** Successful. All required features continued to work correctly, and invalid inputs were rejected.