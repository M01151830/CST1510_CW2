import streamlit as st
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

from auth import require_login

st.title("Register and Login")

if "users" not in st.session_state:
    st.session_state.users = {}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if st.session_state.logged_in:
    st.success("You are logged in! Welcome to the protected page.")
    st.stop()

st.subheader("Register")

with st.form("register_form"):
    new_username = st.text_input("Create username")
    new_password = st.text_input("Create password", type="password")
    register = st.form_submit_button("Register")

if register:
    if new_username and new_password:
        st.session_state.users[new_username] = new_password
        st.success("Registration successful!")
    else:
        st.warning("Please enter a username and password.")

st.subheader("Login")

with st.form("login_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    login = st.form_submit_button("Login")

if login:
    if st.session_state.users.get(username) == password:
        st.session_state.logged_in = True
        st.rerun()
    else:
        st.error("Incorrect username or password.")