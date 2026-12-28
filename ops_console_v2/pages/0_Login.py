import time
import streamlit as st
from backend.connection import init_all_dbs, get_users_connection
from backend.accounts import register_user, verify_login
from Home import init_session

st.set_page_config(page_title="Login — Tech Ops Hub", layout="centered")
init_all_dbs()
init_session()

st.title("Login / Register")

tab_login, tab_reg = st.tabs(["Log in", "Register"])

with tab_login:
    u = st.text_input("Username", key="login_user")
    p = st.text_input("Password", type="password", key="login_pass")
    if st.button("Log in"):
        conn = get_users_connection()
        user = verify_login(conn, u, p)
        conn.close()
        if user:
            st.session_state["logged_in"] = True
            st.session_state["user"] = user
            st.session_state["last_activity"] = time.time()
            st.success(f"Welcome, {user.username}!")
            st.switch_page("Home.py")
        else:
            st.error("Invalid username or password.")

with tab_reg:
    nu = st.text_input("New username", key="reg_user")
    npw = st.text_input("New password", type="password", key="reg_pass")
    if st.button("Create account"):
        conn = get_users_connection()
        ok, msg = register_user(conn, nu, npw)
        conn.close()
        if ok:
            st.success(msg)
        else:
            st.error(msg)
