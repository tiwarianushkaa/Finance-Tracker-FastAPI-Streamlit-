import streamlit as st
import requests

BASE_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Finance Tracker", layout="centered")

st.title(" Finance Tracker Dashboard")

# ---------------- AUTH ---------------- #

st.sidebar.title("Authentication")

auth_mode = st.sidebar.radio("Choose", ["Login", "Signup"])

username = st.sidebar.text_input("Username")
password = st.sidebar.text_input("Password", type="password")

# SIGNUP
if auth_mode == "Signup":
    role = st.sidebar.selectbox("Role", ["user", "admin"])

    if st.sidebar.button("Signup"):
        res = requests.post(
            f"{BASE_URL}/auth/signup",
            json={
                "username": username,
                "password": password,
                "role": role
            }
        )
        st.sidebar.write(res.json())

# LOGIN
if auth_mode == "Login":
    if st.sidebar.button("Login"):
        res = requests.post(
            f"{BASE_URL}/auth/login",
            json={
                "username": username,
                "password": password
            }
        )

        if res.status_code == 200:
            token = res.json()["access_token"]
            st.session_state["token"] = token
            st.sidebar.success("Logged in!")
        else:
            st.sidebar.error(res.text)

# ---------------- CHECK LOGIN ---------------- #

if "token" not in st.session_state:
    st.warning("Please login first")
    st.stop()

headers = {
    "Authorization": f"Bearer {st.session_state['token']}"
}

# ---------------- MENU ---------------- #

menu = st.selectbox(
    "Choose Action",
    [
        "Add Transaction",
        "View Transactions",
        "Pagination",
        "Sorting",
        "Analytics",
        "Delete Transaction (Admin)"
    ]
)

# ---------------- ADD ---------------- #

if menu == "Add Transaction":
    st.subheader(" Add Transaction")

    amount = st.number_input("Amount")
    category = st.text_input("Category")
    type_ = st.selectbox("Type", ["income", "expense"])

    if st.button("Submit"):
        res = requests.post(
            f"{BASE_URL}/transactions/",
            json={
                "amount": amount,
                "category": category,
                "type": type_
            },
            headers=headers
        )

        st.write(res.json())

# ---------------- VIEW ---------------- #

if menu == "View Transactions":
    st.subheader(" All Transactions")

    res = requests.get(
        f"{BASE_URL}/transactions/paginated?skip=0&limit=100",
        headers=headers
    )

    st.json(res.json())

# ---------------- PAGINATION ---------------- #

if menu == "Pagination":
    st.subheader(" Pagination")

    skip = st.number_input("Skip", 0)
    limit = st.number_input("Limit", 5)

    if st.button("Fetch"):
        res = requests.get(
            f"{BASE_URL}/transactions/paginated?skip={skip}&limit={limit}",
            headers=headers
        )

        st.json(res.json())

# ---------------- SORTING ---------------- #

if menu == "Sorting":
    st.subheader(" Sorting")

    sort_by = st.selectbox("Sort By", ["id", "amount", "category"])
    order = st.selectbox("Order", ["asc", "desc"])

    if st.button("Sort"):
        res = requests.get(
            f"{BASE_URL}/transactions/sorted?sort_by={sort_by}&order={order}",
            headers=headers
        )

        st.json(res.json())

# ---------------- ANALYTICS ---------------- #

if menu == "Analytics":
    st.subheader(" Summary")

    if st.button("Get Summary"):
        res = requests.get(
            f"{BASE_URL}/transactions/summary",
            headers=headers
        )

        st.json(res.json())

# ---------------- DELETE ---------------- #

if menu == "Delete Transaction (Admin)":
    st.subheader(" Delete Transaction")

    txn_id = st.number_input("Transaction ID", step=1)

    if st.button("Delete"):
        res = requests.delete(
            f"{BASE_URL}/transactions/{int(txn_id)}",
            headers=headers
        )

        st.write(res.json())