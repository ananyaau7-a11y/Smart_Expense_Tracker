
import streamlit as st
from datetime import date
import database

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Smart Expense Tracker",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

database.init_db()

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    .main-title {
        font-size: 2.2rem;
        font-weight: 800;
        color: #269D80;
        margin-bottom: 0;
    }

    .subtitle {
        color: #888888;
        font-size: 1rem;
        margin-top: 5px;
    }

    div[data-testid="stMetric"] {
        background-color: rgba(38, 157, 128, 0.08);
        border: 1px solid rgba(38, 157, 128, 0.18);
        padding: 20px;
        border-radius: 14px;
    }

    div[data-testid="stMetricLabel"] {
        font-weight: 600;
    }

    div[data-testid="stMetricValue"] {
        color: #269D80;
    }

    section[data-testid="stSidebar"] {
        border-right: 1px solid rgba(128,128,128,0.2);
    }

    .section-caption {
        color: #888888;
        font-size: 0.9rem;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HELPER FUNCTION
# --------------------------------------------------

def rupees(amount):
    return f"₹{amount:,.2f}"


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<p class="main-title">💰 Smart Expense Tracker</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">Track your spending. Understand your habits. Manage smarter.</p>',
    unsafe_allow_html=True
)

st.divider()


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.markdown("## 💰 Expense Tracker")
st.sidebar.caption("PERSONAL FINANCE MANAGEMENT")

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "🏠 Dashboard",
        "➕ Add Expense",
        "📋 View Expenses",
        "📊 Category Summary"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("### About")
st.sidebar.caption(
    "A simple expense management application built using Python, Streamlit and SQLite."
)

st.sidebar.divider()
st.sidebar.caption("Python • Streamlit • SQLite")


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "🏠 Dashboard":

    st.header("Dashboard Overview")
    st.caption("A quick overview of your spending activity.")

    expenses = database.get_expenses()
    total = database.get_total_expense()
    highest = database.get_highest_expense()

    count = len(expenses)
    average = total / count if count > 0 else 0

    # Metric cards
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            label="💰 Total Expenses",
            value=rupees(total)
        )

    with col2:
        st.metric(
            label="🧾 Number of Expenses",
            value=count
        )

    with col3:
        st.metric(
            label="📈 Average Expense",
            value=rupees(average)
        )

    st.divider()

    # Highest expense
    st.subheader("🏆 Highest Expense")

    if highest:
        with st.container(border=True):
            h1, h2, h3 = st.columns(3)

            with h1:
                st.caption("Expense Name")
                st.subheader(highest[0])

            with h2:
                st.caption("Amount")
                st.subheader(rupees(highest[1]))

            with h3:
                st.caption("Category")
                st.subheader(highest[2])

            st.caption(f"Date: {highest[3]}")

    else:
        st.info("No expenses available. Add your first expense!")

    st.divider()

    # Category overview
    st.subheader("📁 Category-wise Spending")

    summary = database.get_category_summary()

    if summary and total > 0:

        for category, amount in summary:

            percentage = (amount / total) * 100

            st.write(
                f"**{category}** — {rupees(amount)}"
            )

            st.progress(
                min(percentage / 100, 1.0),
                text=f"{percentage:.1f}% of total spending"
            )

    else:
        st.info("No category data available yet.")


# --------------------------------------------------
# ADD EXPENSE
# --------------------------------------------------

elif page == "➕ Add Expense":

    st.header("➕ Add a New Expense")
    st.caption("Enter the details below to record your spending.")

    with st.container(border=True):

        with st.form("expense_form", clear_on_submit=True):

            expense_name = st.text_input(
                "Expense Name",
                placeholder="Example: Lunch, Bus Pass, Books"
            )

            amount = st.number_input(
                "Amount (₹)",
                min_value=0.0,
                value=0.0,
                step=10.0,
                format="%.2f"
            )

            category = st.selectbox(
                "Category",
                database.CATEGORIES
            )

            expense_date = st.date_input(
                "Expense Date",
                value=date.today(),
                max_value=date.today()
            )

            submitted = st.form_submit_button(
                "💾 Save Expense",
                type="primary",
                use_container_width=True
            )

            if submitted:

                if not expense_name.strip():
                    st.error("Please enter an expense name.")

                elif amount <= 0:
                    st.error("Amount must be greater than zero.")

                else:
                    try:
                        database.add_expense(
                            expense_name,
                            amount,
                            category,
                            expense_date.strftime("%Y-%m-%d")
                        )

                        st.success(
                            f"Expense '{expense_name}' added successfully!"
                        )

                    except Exception as e:
                        st.error(f"Unable to save expense: {e}")


# --------------------------------------------------
# VIEW EXPENSES
# --------------------------------------------------

elif page == "📋 View Expenses":

    st.header("📋 All Expenses")
    st.caption("View all your recorded expense transactions.")

    expenses = database.get_expenses()

    if expenses:

        st.metric(
            "Total Records",
            len(expenses)
        )

        st.divider()

        # Table headings
        header = st.columns([0.7, 2, 1.3, 1.5, 1.5])

        headings = [
            "ID",
            "Expense Name",
            "Amount",
            "Category",
            "Date"
        ]

        for col, heading in zip(header, headings):
            col.markdown(f"**{heading}**")

        st.divider()

        # Expense records
        for expense in expenses:

            row = st.columns([0.7, 2, 1.3, 1.5, 1.5])

            row[0].write(expense[0])
            row[1].write(expense[1])
            row[2].write(rupees(expense[2]))
            row[3].write(expense[3])
            row[4].write(expense[4])

            st.divider()

    else:
        st.info("No expenses found. Add your first expense!")


# --------------------------------------------------
# CATEGORY SUMMARY
# --------------------------------------------------

elif page == "📊 Category Summary":

    st.header("📊 Category-wise Expense Summary")
    st.caption("Understand how your money is distributed across categories.")

    summary = database.get_category_summary()
    total = database.get_total_expense()

    if summary and total > 0:

        for category, amount in summary:

            percentage = (amount / total) * 100

            with st.container(border=True):

                st.subheader(category)

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "Total Spending",
                        rupees(amount)
                    )

                with col2:
                    st.metric(
                        "Percentage of Spending",
                        f"{percentage:.1f}%"
                    )

                st.progress(
                    min(percentage / 100, 1.0)
                )

        st.divider()

        st.metric(
            "💰 Overall Spending",
            rupees(total)
        )

    else:
        st.info("No expenses available for category summary.")
