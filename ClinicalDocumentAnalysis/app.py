"""Streamlit app: upload clinical PDFs, extract fields, download a CSV.  Run with:  streamlit run app.py"""
import streamlit as st

from utils import create_docs

st.set_page_config(page_title="Clinical Document Extraction")
st.title("Extract clinical documents")
pdfs = st.file_uploader("Upload clinical records (PDF)", type=["pdf"], accept_multiple_files=True)
if st.button("Extract data") and pdfs:
    with st.spinner("Reading the documents..."):
        df = create_docs(pdfs)
    st.dataframe(df)
    st.download_button("Download CSV", df.to_csv(index=False).encode("utf-8"), "clinical_extract.csv", "text/csv")
