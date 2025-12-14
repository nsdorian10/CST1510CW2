import streamlit as st
from app.security.password import hash_password, is_strong_password
from app.data.users import user_exists, insert_user

st.title("Register")

new_user = st.text_input("Username")
new_pass = st.text_input("Password", type="password")
confirm = st.text_input("Confirm Password", type="password")

if st.button("Register"):
    if not new_user or not new_pass:
        st.error("All fields are required.")
    elif new_pass != confirm:
        st.error("Passwords do not match.")
    elif not is_strong_password(new_pass):
        st.error(
            "Password must be at least 8 characters and include "
            "uppercase, lowercase, number, and symbol."
        )
    elif user_exists(new_user):
        st.error("Username already exists.")
    else:
        hashed = hash_password(new_pass)
        insert_user(new_user, new_pass, hashed)
        st.success("Account created successfully. You can now log in.")
        st.markdown("Already have an account?")
st.page_link("pages/Login.py", label="Login here")

