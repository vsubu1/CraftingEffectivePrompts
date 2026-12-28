"""Streamlit app for Hugging Face Spaces.  Add ANTHROPIC_API_KEY as a Space secret, then run:  streamlit run app.py"""
import streamlit as st

from utils import get_response

st.set_page_config(page_title="Tell me a story")
st.header("Generate a moral story")
col1, col2 = st.columns(2)
style = col1.selectbox("Story style", ("Suspense", "Adventure", "Fantasy", "Historical", "Mystery"))
age = col2.selectbox("Age group", ("Kids", "Teenagers", "Adults"))
if st.button("Generate"):
    with st.spinner("Calling the model..."):
        st.write(get_response(style, age))
