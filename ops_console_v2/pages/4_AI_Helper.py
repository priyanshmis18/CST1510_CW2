import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq
from Home import init_session, require_login
from backend.tables import load_table

load_dotenv()

st.set_page_config(page_title="AI Helper", layout="wide")
init_session()
require_login()

st.title("AI Helper")

domain_label = st.selectbox(
    "Choose database to query",
    ["Dataset Health (ai_models.db)", "Incident Console (cyber_incidents.db)", "Ops Console (it_ops.db)"],
)
key_map = {
    "Dataset Health (ai_models.db)": "ai_models",
    "Incident Console (cyber_incidents.db)": "security_events",
    "Ops Console (it_ops.db)": "support_tickets",
}
df = load_table(key_map[domain_label])
question = st.text_input("Ask a question about this table")

if st.button("Ask Groq") and question:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        st.error("GROQ_API_KEY is missing in .env or Streamlit Secrets.")
    else:
        client = Groq(api_key=api_key)
        system_prompt = (
            "Answer strictly using the dataset below.\n\n"
            + df.to_string(index=False)
        )
        resp = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question},
            ],
        )
        st.write(resp.choices[0].message.content)
