
import sqlite3
import math
from datetime import datetime
from contextlib import contextmanager

# --------------------------------------------------
# DATABASE CONFIGURATION
# --------------------------------------------------

DB_NAME = "expenses.db"

CATEGORIES = [
    "Food",
    "Travel",
    "Education",
    "Entertainment",
    "Shopping",
    "Others"
]


# --------------------------------------------------
# DATABASE CONNECTION
# --------------------------------------------------

def get_connection():
    """Create a reliable SQLite database connection."""
    return sqlite3.connect(DB_NAME, timeout=10)


@contextmanager
def db_session():
    """Manage database connections and transactions safely."""
    conn = get_connection()

    try:
        yield conn
        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


# --------------------------------------------------
# INITIALIZE DATABASE
# --------------------------------------------------

def init_db():
    """Create the expenses table and insert sample data if empty."""

    with db_session() as conn:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                expense_id INTEGER PRIMARY KEY AUTOINCREMENT,
                expense_name TEXT NOT NULL,
                amount REAL NOT NULL CHECK(amount > 0),
                category TEXT NOT NULL
                    CHECK(category IN (
                        'Food', 'Travel', 'Education',
                        'Entertainment', 'Shopping', 'Others'
                    )),
                expense_date TEXT NOT NULL
            )
        """)

        cursor.execute("SELECT COUNT(*) FROM expenses")
        count = cursor.fetchone()[0]

        if count == 0:

            sample_data = [
                ("Pizza", 300, "Food", "2026-08-20"),
                ("Bus Pass", 500, "Travel", "2026-08-21"),
                ("Notebook", 200, "Education", "2026-08-22"),
                ("Movie", 250, "Entertainment", "2026-08-23"),
                ("T-Shirt", 600, "Shopping", "2026-08-24")
            ]

            cursor.executemany("""
                INSERT INTO expenses
                (expense_name, amount, category, expense_date)
                VALUES (?, ?, ?, ?)
            """, sample_data)


# --------------------------------------------------
# INPUT VALIDATION
# --------------------------------------------------

def validate_expense(name, amount, category, expense_date):
    """Validate expense details before database insertion."""

    if not isinstance(name, str) or not name.strip():
        raise ValueError("Expense name cannot be empty.")

    try:
        amount = float(amount)
    except (TypeError, ValueError):
        raise ValueError("Amount must be a valid number.")

    if not math.isfinite(amount) or amount <= 0:
        raise ValueError("Amount must be a finite number greater than zero.")

    if category not in CATEGORIES:
        raise ValueError("Invalid expense category.")

    if not isinstance(expense_date, str):
        raise ValueError("Expense date must be a valid date string.")

    try:
        parsed_date = datetime.strptime(
            expense_date, "%Y-%m-%d"
        )
        if parsed_date.strftime("%Y-%m-%d") != expense_date:
            raise ValueError
    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format.")

    return name.strip(), amount


# --------------------------------------------------
# ADD EXPENSE
# --------------------------------------------------

def add_expense(name, amount, category, expense_date):
    """Validate and insert a new expense."""

    name, amount = validate_expense(
        name, amount, category, expense_date
    )

    with db_session() as conn:
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO expenses
            (expense_name, amount, category, expense_date)
            VALUES (?, ?, ?, ?)
        """, (name, amount, category, expense_date))


# --------------------------------------------------
# VIEW ALL EXPENSES
# --------------------------------------------------

def get_expenses():
    """Retrieve all expense records."""

    with db_session() as conn:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT expense_id, expense_name, amount,
                   category, expense_date
            FROM expenses
            ORDER BY expense_date DESC, expense_id DESC
        """)

        return cursor.fetchall()


# --------------------------------------------------
# CALCULATE TOTAL EXPENSE
# --------------------------------------------------

def get_total_expense():
    """Calculate total spending."""

    with db_session() as conn:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT COALESCE(SUM(amount), 0)
            FROM expenses
        """)

        return cursor.fetchone()[0]


# --------------------------------------------------
# FIND HIGHEST EXPENSE
# --------------------------------------------------

def get_highest_expense():
    """Retrieve the highest individual expense."""

    with db_session() as conn:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT expense_name, amount, category, expense_date
            FROM expenses
            ORDER BY amount DESC, expense_id ASC
            LIMIT 1
        """)

        return cursor.fetchone()


# --------------------------------------------------
# CATEGORY-WISE SUMMARY
# --------------------------------------------------

def get_category_summary():
    """Calculate spending grouped by category."""

    with db_session() as conn:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT category, SUM(amount)
            FROM expenses
            GROUP BY category
            ORDER BY SUM(amount) DESC
        """)

        return cursor.fetchall()
