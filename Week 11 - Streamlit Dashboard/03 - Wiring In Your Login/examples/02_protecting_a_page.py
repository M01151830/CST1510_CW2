import streamlit as st
from auth import require_login

st.title("Protected Dashboard")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.warning("Please log in to access the dashboard.")

    if st.button("Log in"):
        st.session_state.logged_in = True
        st.rerun()

require_login()

st.success("Welcome to the dashboard!")
st.write("You are now logged in.")