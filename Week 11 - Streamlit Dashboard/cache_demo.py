import time
import streamlit as st

@st.cache_data
def load_rows(n):
    time.sleep(1)
    return list(range(n))

start = time.perf_counter()
rows = load_rows(3)
elapsed = time.perf_counter() - start

st.write(rows)
st.caption(f"Elapsed: {elapsed:.3f}s")
