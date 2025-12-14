import streamlit as st
from app.security.password import verify_password
from app.data.users import get_user

st.title("Login")

username = st.text_input("Username")
password = st.text_input("Password", type="password")

if st.button("Login"):
    user = get_user(username)

    if not user:
        st.error("Invalid username or password.")
    else:
        if verify_password(password, user["password_hash"]):
            st.success(f"Welcome, {username}")
            st.session_state["authenticated"] = True
        else:
            st.error("Invalid username or password.")
st.markdown("Don't have an account?")
st.page_link("pages/Register.py", label="Register here")
