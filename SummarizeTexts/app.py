"""Streamlit app: upload a .txt file and get a summary.  Run with:  streamlit run app.py"""
import streamlit as st

from utils import query_agent

st.title("Summarize data")
file = st.file_uploader("Upload a text file", type="txt")
if st.button("Summarize") and file:
    st.write(query_agent(file.getvalue().decode("utf-8")))
