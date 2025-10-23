import streamlit as st
from main import hybrid_search
from rag_agent import run_rag_agent

st.title("🚀 Log-RAG Copilot Demo")

query = st.text_input("Ask a question about the logs:")

if st.button("Analyze"):
    with st.spinner("Retrieving relevant logs..."):
        retrieved = hybrid_search(query)

    st.subheader("Retrieved Logs:")
    for log in retrieved:
        st.text(f"[{log['timestamp']}] {log['service_name']} [{log['severity']}]: {log['message']}")

    st.subheader("RAG Agent Analysis:")
    analysis = run_rag_agent(retrieved, query)
    st.text(analysis)
