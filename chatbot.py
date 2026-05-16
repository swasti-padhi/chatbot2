import streamlit as st

from openai import OpenAI

from dotenv import load_dotenv

import os

# ── SETUP ──

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ── PAGE CONFIG ──

st.set_page_config(page_title="My AI Chatbot", page_icon="🤖")

st.title("🤖 My First AI Chatbot")

st.caption("Built with Streamlit + OpenAI | C40 AI Accelerator Bootcamp")

# ── SIMPLE CHAT ──

user_message = st.text_input("Ask me anything:")

if user_message:

    with st.spinner("Thinking..."):

        response = client.chat.completions.create(

            model="gpt-4o-mini",

            messages=[

                {"role": "user", "content": user_message}

            ],

            temperature=0.7

        )

    st.write(response.choices[0].message.content)
