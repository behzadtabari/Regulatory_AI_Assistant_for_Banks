import streamlit as st
import requests

st.title("Regulatory AI Assistant")

question = st.text_input("Ask about banking regulation")

if st.button("Ask"):

    res = requests.post(
        "http://localhost:8000/chat",
        params={"question": question}
    )

    answer = res.json()["answer"]

    st.write(answer)