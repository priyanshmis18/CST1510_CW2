import streamlit as st
import plotly.express as px
from Home import init_session, require_login
from backend.connection import init_domain_db
from backend.tables import load_table, add_row, delete_row

st.set_page_config(page_title="Incident Console", layout="wide")
init_session()
require_login()
init_domain_db("security_events")

st.title("Incident Console (Cyber Security)")
st.caption("Dedicated database: `datasets/cyber_incidents.db`")

df = load_table("security_events")

m1, m2, m3 = st.columns(3)
m1.metric("Total Log Events", len(df))
m2.metric("Critical / High", int(df["severity"].isin(["Critical", "High"]).sum()) if len(df) else 0)
m3.metric("Open / Investigating", int(df["status"].isin(["Open", "Investigating"]).sum()) if len(df) else 0)

if len(df):
    sev_counts = df["severity"].value_counts().reset_index()
    sev_counts.columns = ["severity", "count"]
    fig = px.bar(sev_counts, x="severity", y="count", color="severity", title="Security Events by Severity")
    st.plotly_chart(fig, use_container_width=True)

st.dataframe(df, use_container_width=True)
st.download_button("Download CSV", df.to_csv(index=False), "security_events.csv", "text/csv")

with st.expander("Add or Delete a Security Event"):
    with st.form("add_sec"):
        c1, c2, c3 = st.columns(3)
        eid = c1.text_input("Event ID", "SEC-7")
        edate = c2.text_input("Event Date", "2026-12-27")
        atype = c3.text_input("Attack Type", "Phishing")
        sev = c1.selectbox("Severity", ["Low", "Medium", "High", "Critical"])
        sysname = c2.text_input("Affected System", "VPN Portal")
        status = c3.selectbox("Status", ["Open", "Investigating", "Contained", "Resolved"])
        if st.form_submit_button("Add Event"):
            ok, msg = add_row("security_events", {
                "event_id": eid, "event_date": edate, "attack_type": atype,
                "severity": sev, "affected_system": sysname, "status": status,
            })
            st.success(msg) if ok else st.error(msg)
            if ok:
                st.rerun()

    if len(df):
        del_id = st.selectbox("Delete Event ID", df["event_id"].tolist())
        confirm = st.checkbox("Confirm delete event")
        if st.button("Delete Selected Event") and confirm:
            ok, msg = delete_row("security_events", del_id)
            st.success(msg) if ok else st.error(msg)
            if ok:
                st.rerun()
