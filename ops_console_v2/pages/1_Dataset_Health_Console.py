import streamlit as st
import plotly.express as px
from Home import init_session, require_login
from backend.connection import init_domain_db
from backend.tables import load_table, add_row, delete_row

st.set_page_config(page_title="Dataset Health Console", layout="wide")
init_session()
require_login()
init_domain_db("ai_models")

st.title("Dataset Health Console (AI / Data Science)")
st.caption("Dedicated database: `datasets/ai_models.db`")

df = load_table("ai_models")

m1, m2, m3 = st.columns(3)
m1.metric("Total Models", len(df))
m2.metric("Avg Accuracy %", f"{df['accuracy_pct'].mean():.1f}" if len(df) else "0")
m3.metric("Avg Latency (ms)", f"{df['latency_ms'].mean():.0f}" if len(df) else "0")

if len(df):
    fig = px.bar(df, x="model_name", y="accuracy_pct", color="status", title="Model Accuracy by Status")
    st.plotly_chart(fig, use_container_width=True)

st.dataframe(df, use_container_width=True)
st.download_button("Download CSV", df.to_csv(index=False), "ai_models.csv", "text/csv")

with st.expander("Add or Delete a Model Record"):
    with st.form("add_ai"):
        c1, c2, c3 = st.columns(3)
        mid = c1.text_input("Model ID", "AI-7")
        mname = c2.text_input("Model Name")
        prov = c3.text_input("Provider", "Local")
        task = c1.text_input("Task Type", "Classification")
        acc = c2.number_input("Accuracy %", 0.0, 100.0, 90.0)
        lat = c3.number_input("Latency (ms)", 0, 5000, 120)
        status = st.selectbox("Status", ["Active", "Testing", "Needs Review"])
        if st.form_submit_button("Add Model"):
            ok, msg = add_row("ai_models", {
                "model_id": mid, "model_name": mname, "provider": prov,
                "task_type": task, "accuracy_pct": acc, "latency_ms": lat, "status": status,
            })
            st.success(msg) if ok else st.error(msg)
            if ok:
                st.rerun()

    if len(df):
        del_id = st.selectbox("Delete Model ID", df["model_id"].tolist())
        confirm = st.checkbox("Confirm delete model")
        if st.button("Delete Selected Model") and confirm:
            ok, msg = delete_row("ai_models", del_id)
            st.success(msg) if ok else st.error(msg)
            if ok:
                st.rerun()
