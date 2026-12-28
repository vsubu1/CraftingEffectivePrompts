"""Streamlit app: upload a text file and ask a question about it.  Run with:  streamlit run app.py"""
import streamlit as st

from utils import query_agent

st.title("Ask your document")
file = st.file_uploader("Upload a text file", type="txt")
question = st.text_area("Question about the document")
if st.button("Answer") and file and question:
    answer, found = query_agent(file.getvalue().decode("utf-8"), question)
    st.write(answer)
    with st.expander("Retrieved chunks"):
        for c in found:
            st.write(c)
