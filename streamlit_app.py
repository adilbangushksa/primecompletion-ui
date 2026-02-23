import streamlit as st
import requests

API_URL = "https://5vrwh82u72p5w0-3000.proxy.runpod.net/rag/query"

st.title("PrimeCompletion RAG Search")

query = st.text_input("Enter your query")
discipline = st.selectbox("Discipline", ["", "Civil", "Mechanical", "Instrument", "Electrical", "Process"])
step = st.selectbox("Step", ["", "Step-1", "Step-2"])
system = st.text_input("System Code (optional)")
subsystem = st.text_input("Subsystem Code (optional)")

if st.button("Search"):
    payload = {
        "query": query,
        "discipline": discipline or None,
        "step": step or None,
        "system": system or None,
        "subsystem": subsystem or None,
        "n_results": 20
    }

    response = requests.post(API_URL, json=payload, timeout=30)
    st.dataframe(response.json())
