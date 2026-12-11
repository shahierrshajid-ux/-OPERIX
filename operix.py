import streamlit as st
import sqlite3
from datetime import datetime, date
import pandas as pd

# ============================================================
# OPERIX — Business Command Center
# ============================================================

st.set_page_config(
    page_title="Operix",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -----------------------------
# Database
# -----------------------------

DB_NAME = "operix.db"


def get_connection():
    return sqlite3.connect(DB_NAME, check_same_thread=False)


conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    role TEXT,
    email TEXT,
    status TEXT DEFAULT 'Active',
    created_at TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS clients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    company TEXT,
    email TEXT,
    phone TEXT,
    status TEXT DEFAULT 'Active',
    created_at TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    client TEXT,
    product TEXT,
    amount REAL,
    status TEXT,
    sale_date TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    assigned_to TEXT,
    priority TEXT,
    status TEXT DEFAULT 'Pending',
    due_date TEXT,
    created_at TEXT
)
""")

conn.commit()


# -----------------------------
# Styling
# -----------------------------

st.markdown("""
<style>

.stApp {
    background-color: #f5f7fb;
}

[data-testid="stSidebar"] {
    background-color: #071a33;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

h1, h2, h3 {
    color: #071a33;
}

.operix-title {
    font-size: 42px;
    font-weight: 800;
    color: #071a33;
    margin-bottom: 0;
}

.operix-subtitle {
    color: #667085;
    font-size: 16px;
    margin-bottom: 25px;
}

.metric-card {
    background: white;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #e5e7eb;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}

.metric-title {
    color: #667085;
    font-size: 14px;
}

.metric-value {
    color: #071a33;
    font-size: 30px;
    font-weight: 700;
}

.section-card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #e5e7eb;
    margin-bottom: 20px;
}

</style>
""", unsafe_allow_html=True)


# -----------------------------
# Helper functions
# -----------------------------

def count_rows(table):
    result = cursor.execute(f"SELECT COUNT(*) FROM {table}").fetchone()
    return result[0]


def total_sales():
    result = cursor.execute(
        "SELECT COALESCE(SUM(amount), 0) FROM sales WHERE status = 'Completed'"
    ).fetchone()
    return result[0]


# -----------------------------
# Sidebar
# -----------------------------

with st.sidebar:

    st.markdown(
        """
        <div style="
            font-size:32px;
            font-weight:800;
            margin-bottom:5px;
        ">
        ◈ OPERIX
        </div>
        <div style="
            font-size:13px;
            opacity:0.7;
            margin-bottom:30px;
        ">
        Business Command Center
        </div>
        """,
        unsafe_allow_html=True
    )

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Employees",
            "Clients",
            "Sales",
            "Tasks",
            "Reports",
            "Settings"
        ]
    )

    st.markdown("---")
    st.caption("Operix v1.0")


# ============================================================
# DASHBOARD
# ============================================================

if page == "Dashboard":

    st.markdown(
        '<div class="operix-title">Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="operix-subtitle">Your business at a glance.</div>',
        unsafe_allow_html=True
    )

    employees = count_rows("employees")
    clients = count_rows("clients")
    sales = total_sales()
    tasks = count_rows("tasks")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-title">Employees</div>
                <div class="metric-value">{employees}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-title">Clients</div>
                <div class="metric-value">{clients}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-title">Revenue</div>
                <div class="metric-value">₹{sales:,.0f}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col4:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-title">Tasks</div>
                <div class="metric-value">{tasks}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Recent Sales")

        sales_df = pd.read_sql_query(
            "SELECT * FROM sales ORDER BY id DESC LIMIT 5",
            conn
        )

        if sales_df.empty:
            st.info("No sales recorded yet.")
        else:
            st.dataframe(
                sales_df,
                use_container_width=True,
                hide_index=True
            )

    with col2:
        st.markdown("### Recent Tasks")

        tasks_df = pd.read_sql_query(
            "SELECT * FROM tasks ORDER BY id DESC LIMIT 5",
            conn
        )

        if tasks_df.empty:
            st.info("No tasks created yet.")
        else:
            st.dataframe(
                tasks_df,
                use_container_width=True,
                hide_index=True
            )


# ============================================================
# EMPLOYEES
# ============================================================

elif page == "Employees":

    st.markdown(
        '<div class="operix-title">Employees</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="operix-subtitle">Manage your team.</div>',
        unsafe_allow_html=True
    )

    with st.expander("＋ Add Employee", expanded=False):

        with st.form("employee_form"):

            name = st.text_input("Full Name")
            role = st.text_input("Role")
            email = st.text_input("Email")
            status = st.selectbox(
                "Status",
                ["Active", "Inactive"]
            )

            submitted = st.form_submit_button("Add Employee")

            if submitted:

                if not name:
                    st.error("Employee name is required.")
                else:

                    cursor.execute(
                        """
                        INSERT INTO employees
                        (name, role, email, status, created_at)
                        VALUES (?, ?, ?, ?, ?)
                        """,
                        (
                            name,
                            role,
                            email,
                            status,
                            datetime.now().isoformat()
                        )
                    )

                    conn.commit()

                    st.success("Employee added successfully.")
                    st.rerun()

    st.markdown("### Employee Directory")

    employees_df = pd.read_sql_query(
        "SELECT id, name, role, email, status FROM employees",
        conn
    )

    if employees_df.empty:
        st.info("No employees added yet.")
    else:
        st.dataframe(
            employees_df,
            use_container_width=True,
            hide_index=True
        )


# ============================================================
# CLIENTS
# ============================================================

elif page == "Clients":

    st.markdown(
        '<div class="operix-title">Clients</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="operix-subtitle">Manage your customers and business relationships.</div>',
        unsafe_allow_html=True
    )

    with st.expander("＋ Add Client"):

        with st.form("client_form"):

            name = st.text_input("Contact Name")
            company = st.text_input("Company")
            email = st.text_input("Email")
            phone = st.text_input("Phone")
            status = st.selectbox(
                "Status",
                ["Active", "Inactive"]
            )

            submitted = st.form_submit_button("Add Client")

            if submitted:

                if not name:
                    st.error("Client name is required.")
                else:

                    cursor.execute(
                        """
                        INSERT INTO clients
                        (name, company, email, phone, status, created_at)
                        VALUES (?, ?, ?, ?, ?, ?)
                        """,
                        (
                            name,
                            company,
                            email,
                            phone,
                            status,
                            datetime.now().isoformat()
                        )
                    )

                    conn.commit()

                    st.success("Client added successfully.")
                    st.rerun()

    st.markdown("### Client Directory")

    clients_df = pd.read_sql_query(
        "SELECT id, name, company, email, phone, status FROM clients",
        conn
    )

    if clients_df.empty:
        st.info("No clients added yet.")
    else:
        st.dataframe(
            clients_df,
            use_container_width=True,
            hide_index=True
        )


# ============================================================
# SALES
# ============================================================

elif page == "Sales":

    st.markdown(
        '<div class="operix-title">Sales</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="operix-subtitle">Track your business revenue.</div>',
        unsafe_allow_html=True
    )

    with st.expander("＋ Record Sale"):

        with st.form("sales_form"):

            client = st.text_input("Client")
            product = st.text_input("Product / Service")
            amount = st.number_input(
                "Amount (₹)",
                min_value=0.0,
                step=100.0
            )

            status = st.selectbox(
                "Status",
                ["Completed", "Pending", "Cancelled"]
            )

            sale_date = st.date_input(
                "Sale Date",
                value=date.today()
            )

            submitted = st.form_submit_button("Record Sale")

            if submitted:

                cursor.execute(
                    """
                    INSERT INTO sales
                    (client, product, amount, status, sale_date)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (
                        client,
                        product,
                        amount,
                        status,
                        str(sale_date)
                    )
                )

                conn.commit()

                st.success("Sale recorded successfully.")
                st.rerun()

    st.markdown("### Sales History")

    sales_df = pd.read_sql_query(
        "SELECT * FROM sales ORDER BY id DESC",
        conn
    )

    if sales_df.empty:
        st.info("No sales recorded yet.")
    else:

        total = sales_df[
            sales_df["status"] == "Completed"
        ]["amount"].sum()

        st.metric(
            "Completed Revenue",
            f"₹{total:,.2f}"
        )

        st.dataframe(
            sales_df,
            use_container_width=True,
            hide_index=True
        )


# ============================================================
# TASKS
# ============================================================

elif page == "Tasks":

    st.markdown(
        '<div class="operix-title">Tasks</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="operix-subtitle">Keep your team focused on what matters.</div>',
        unsafe_allow_html=True
    )

    with st.expander("＋ Create Task"):

        with st.form("task_form"):

            title = st.text_input("Task Title")
            assigned_to = st.text_input("Assigned To")

            priority = st.selectbox(
                "Priority",
                ["Low", "Medium", "High", "Urgent"]
            )

            status = st.selectbox(
                "Status",
                ["Pending", "In Progress", "Completed"]
            )

            due_date = st.date_input(
                "Due Date",
                value=date.today()
            )

            submitted = st.form_submit_button("Create Task")

            if submitted:

                if not title:
                    st.error("Task title is required.")
                else:

                    cursor.execute(
                        """
                        INSERT INTO tasks
                        (title, assigned_to, priority, status, due_date, created_at)
                        VALUES (?, ?, ?, ?, ?, ?)
                        """,
                        (
                            title,
                            assigned_to,
                            priority,
                            status,
                            str(due_date),
                            datetime.now().isoformat()
                        )
                    )

                    conn.commit()

                    st.success("Task created successfully.")
                    st.rerun()

    st.markdown("### Task List")

    tasks_df = pd.read_sql_query(
        "SELECT * FROM tasks ORDER BY id DESC",
        conn
    )

    if tasks_df.empty:
        st.info("No tasks created yet.")
    else:
        st.dataframe(
            tasks_df,
            use_container_width=True,
            hide_index=True
        )


# ============================================================
# REPORTS
# ============================================================

elif page == "Reports":

    st.markdown(
        '<div class="operix-title">Reports</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="operix-subtitle">Understand your business performance.</div>',
        unsafe_allow_html=True
    )

    sales_df = pd.read_sql_query(
        "SELECT * FROM sales",
        conn
    )

    if sales_df.empty:

        st.info("Record some sales to generate reports.")

    else:

        completed = sales_df[
            sales_df["status"] == "Completed"
        ]

        pending = sales_df[
            sales_df["status"] == "Pending"
        ]

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Total Sales",
                len(sales_df)
            )

        with col2:
            st.metric(
                "Completed Revenue",
                f"₹{completed['amount'].sum():,.0f}"
            )

        with col3:
            st.metric(
                "Pending Sales",
                f"₹{pending['amount'].sum():,.0f}"
            )

        st.markdown("### Revenue by Product")

        product_revenue = (
            completed
            .groupby("product")["amount"]
            .sum()
            .sort_values(ascending=False)
        )

        if not product_revenue.empty:
            st.bar_chart(product_revenue)

        st.markdown("### Sales Data")

        st.dataframe(
            sales_df,
            use_container_width=True,
            hide_index=True
        )


# ============================================================
# SETTINGS
# ============================================================

elif page == "Settings":

    st.markdown(
        '<div class="operix-title">Settings</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="operix-subtitle">Manage your Operix workspace.</div>',
        unsafe_allow_html=True
    )

    st.markdown("### Workspace")

    company_name = st.text_input(
        "Company Name",
        value="My Company"
    )

    currency = st.selectbox(
        "Currency",
        ["INR (₹)", "USD ($)", "EUR (€)", "GBP (£)"]
    )

    st.markdown("### Language")

    st.info("English is currently the only supported language.")

    st.markdown("### About Operix")

    st.write(
        "Operix is a business command center designed to help "
        "startups and small businesses manage their operations."
    )

    st.caption("Operix v1.0")


# -----------------------------
# Footer
# -----------------------------

st.markdown("---")

st.caption(
    "OPERIX • Manage. Analyze. Grow."
)