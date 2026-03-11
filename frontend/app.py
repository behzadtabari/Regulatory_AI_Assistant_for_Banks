import streamlit as st
import requests

st.title("Regulatory AI Assistant")

question = st.text_input("Ask about banking regulation")

if st.button("Ask"):
    with st.spinner("Searching regulatory documents..."):
        res = requests.post(
        "http://backend:8000/chat",
        params={"question": question}
        )
        print(res.status_code)
        print(res.text)


        response = res.json()

        answer = response["answer"]
        sources = response.get("sources", [])

        st.write("### Answer")
        st.write(answer)

        st.write("---")
        st.write("### Sources")

        for s in sources:
            st.write("•", s)