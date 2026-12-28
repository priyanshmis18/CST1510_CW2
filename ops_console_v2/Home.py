import time
import streamlit as st
from backend.connection import init_all_dbs

TIMEOUT_SECONDS = 20 * 60


def init_session():
    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = False
    if "user" not in st.session_state:
        st.session_state["user"] = None
    if "last_activity" not in st.session_state:
        st.session_state["last_activity"] = time.time()


def check_timeout():
    if st.session_state.get("logged_in"):
        elapsed = time.time() - st.session_state.get("last_activity", time.time())
        if elapsed > TIMEOUT_SECONDS:
            st.session_state["logged_in"] = False
            st.session_state["user"] = None
            st.warning("Session expired after 20 minutes. Please log in again.")
        else:
            st.session_state["last_activity"] = time.time()


def require_login():
    check_timeout()
    if not st.session_state.get("logged_in"):
        st.info("Please log in on the Login page first.")
        st.stop()


def main():
    st.set_page_config(page_title="Tech Ops Hub", layout="wide")
    init_all_dbs()
    init_session()
    check_timeout()

    st.title("Tech Ops Hub")
    st.write("Choose a dedicated console from the sidebar — each runs on its own SQLite database.")

    c1, c2, c3 = st.columns(3)
    with c1:
        st.subheader("Dataset Health Console")
        st.caption("Lane: AI / Data Science")
        st.write("DB: `datasets/ai_models.db`")
    with c2:
        st.subheader("Incident Console")
        st.caption("Lane: Cyber Security")
        st.write("DB: `datasets/cyber_incidents.db`")
    with c3:
        st.subheader("Ops Console")
        st.caption("Lane: IT")
        st.write("DB: `datasets/it_ops.db`")

    if st.session_state.get("logged_in") and st.session_state.get("user"):
        st.sidebar.success(f"Signed in as {st.session_state['user'].username}")
        if st.sidebar.button("Log out"):
            st.session_state["logged_in"] = False
            st.session_state["user"] = None
            st.rerun()
    else:
        st.sidebar.info("Not signed in — open **0 Login**.")


if __name__ == "__main__":
    main()
