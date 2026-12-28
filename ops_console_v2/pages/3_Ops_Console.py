import streamlit as st
import plotly.express as px
from Home import init_session, require_login
from backend.connection import init_domain_db
from backend.tables import load_table, add_row, delete_row

st.set_page_config(page_title="Ops Console", layout="wide")
init_session()
require_login()
init_domain_db("support_tickets")

st.title("Ops Console (IT)")
st.caption("Dedicated database: `datasets/it_ops.db`")

df = load_table("support_tickets")

m1, m2, m3 = st.columns(3)
m1.metric("Total Tickets", len(df))
m2.metric("Avg Resolution (hrs)", f"{df['resolution_hours'].mean():.1f}" if len(df) else "0")
m3.metric("Open / In Progress", int(df["status"].isin(["Open", "In Progress"]).sum()) if len(df) else 0)

if len(df):
    avg_by_cat = df.groupby("category")["resolution_hours"].mean().reset_index()
    fig = px.bar(avg_by_cat, x="category", y="resolution_hours", title="Avg Resolution Hours by Category")
    st.plotly_chart(fig, use_container_width=True)

st.dataframe(df, use_container_width=True)
st.download_button("Download CSV", df.to_csv(index=False), "support_tickets.csv", "text/csv")

with st.expander("Add or Delete a Support Ticket"):
    with st.form("add_tix"):
        c1, c2, c3 = st.columns(3)
        tid = c1.text_input("Ticket ID", "TIX-7")
        cdate = c2.text_input("Created Date", "2026-12-27")
        cat = c3.text_input("Category", "Wi-Fi Drop")
        prio = c1.selectbox("Priority", ["Low", "Medium", "High"])
        team = c2.text_input("Assigned Team", "Network Team")
        hrs = c3.number_input("Resolution Hours", 0.0, 200.0, 2.0)
        status = st.selectbox("Status", ["Open", "In Progress", "Closed"])
        if st.form_submit_button("Add Ticket"):
            ok, msg = add_row("support_tickets", {
                "ticket_id": tid, "created_date": cdate, "category": cat,
                "priority": prio, "assigned_team": team, "resolution_hours": hrs, "status": status,
            })
            st.success(msg) if ok else st.error(msg)
            if ok:
                st.rerun()

    if len(df):
        del_id = st.selectbox("Delete Ticket ID", df["ticket_id"].tolist())
        confirm = st.checkbox("Confirm delete ticket")
        if st.button("Delete Selected Ticket") and confirm:
            ok, msg = delete_row("support_tickets", del_id)
            st.success(msg) if ok else st.error(msg)
            if ok:
                st.rerun()
