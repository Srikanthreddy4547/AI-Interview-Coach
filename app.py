import streamlit as st
from questions import questions

st.title("AI Interview Coach")

name = st.text_input("Enter Your Name")

role = st.selectbox(
    "Select Job Role",
    ["Data Analyst", "Python Developer"]
)

if st.button("Generate Interview Questions"):
    st.success(f"Welcome {name}")

    st.subheader("Interview Questions")

    for q in questions[role]:
        st.write("•", q)