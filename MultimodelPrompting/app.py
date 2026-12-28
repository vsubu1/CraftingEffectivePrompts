"""Streamlit app: upload an image and ask about it.  Run with:  streamlit run app.py"""
import tempfile
from pathlib import Path

import streamlit as st

from utils import PROMPT, query_agent

st.title("Image analysis")
file = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg", "webp", "gif"])
question = st.text_area("Question about the image", PROMPT)
if st.button("Describe the image") and file:
    st.image(file)
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / file.name
        path.write_bytes(file.getvalue())
        st.write(query_agent(path, question))
