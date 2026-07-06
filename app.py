import os
import streamlit as st
from groq import Groq

api_key = os.environ.get("GROQ_API_KEY")

st.title("AI DevOps Teammate")

if not api_key:
    st.error("GROQ_API_KEY is not configured.")
    st.stop()

client = Groq(api_key=api_key)

question = st.text_input("Ask DevOps Question")

if question:
    with st.spinner("AI DevOps Teammate is thinking..."):
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an AI DevOps Engineer. "
                        "Help users troubleshoot AWS, Terraform, "
                        "Docker, and Kubernetes problems. "
                        "Give clear step-by-step answers."
                    )
                },
                {
                    "role": "user",
                    "content": question
                }
            ]
        )

        answer = response.choices[0].message.content
        st.write(answer)