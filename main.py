import streamlit as st
# Helper functions from our own files in the app_model folder
from pathlib import Path
from app_model.db import connect_database                       # Opens the SQLite database
from app_model.schema import create_user_table                  # Makes the users table if missing 
from app_model.session import init_session, log_in, log_out     # Remembers who is logged in
from app_model.users import get_user, login_user, register_user # check/adds users
from app_model.models import User
from app_model.records import count_records, load_csv
st.set_page_config(page_title="CST1510 Data App", layout="wide")
init_session()

# Open the database and makes sure the user table exists
conn = connect_database()
create_user_table(conn)
DATA_PATH = Path(__file__).parent / "DATA" / "raw.csv"
try:
    count_records(conn)
except Exception:
    load_csv(conn, DATA_PATH)

st.title("CST1510 Data App")

if st.session_state["logged_in"]:
    st.success(f"You are logged in as {st.session_state['username']}.")
    st.write("Use the menu on the left: **Data**, **Dashboard** and **Manage**.")
    if st.button("Log out"):
        log_out() # clear the login values
        st.rerun()# reload the page so that the forms come back
else:
    login_tab, register_tab = st.tabs(["Log in", "Register"])

    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Log in")
        if submitted:
            # login_user checks the password against the stored bcrypt hash
            ok, message = login_user(conn, username, password)

            if ok:
                row = get_user(conn, username.strip())    # users's row from the database
                user = User(*row)                         # turn the row into a User object
                log_in(user.username, user.role)          # copy the username and role into session_state 
                st.rerun()
            else:
                st.error(message)

    with register_tab:
        with st.form("register_form"):
            new_name = st.text_input("Choose a username")
            new_password = st.text_input("Choose a password (8+ characters)", type="password")
            confirm = st.text_input("Confirm password", type="password")
            registered = st.form_submit_button("Register")
        if registered:
            if new_password != confirm:
                st.error("The two passwords do not match.")
            else:
                # register_user hashes the password and saves the new user
                ok, message = register_user(conn, new_name, new_password)
                if ok:
                    st.success(message)
                else:
                    st.error(message)

conn.close() # close the database when the page finishes