import streamlit as st

st.title("Counter Challenge")

name = st.text_input("Enter your name")

if "counter" not in st.session_state:
    st.session_state.counter = 0

if st.button("Click me"):
    st.session_state.counter += 1

st.write("Your name is:", name)
st.write("Button clicked:", st.session_state.counter, "times")