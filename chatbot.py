import streamlit as st

from openai import OpenAI

from dotenv import load_dotenv

import os

# ── SETUP ──

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ── CC-SC-R SYSTEM PROMPT ──

# This is where your prompt engineering lives in production.

# Change this to match YOUR domain (see bottom of this doc).

SYSTEM_PROMPT = """

Context: You are a knowledgeable AI assistant helping senior 

professionals who are learning to build AI applications. You 

explain technical concepts using simple analogies and real-world 

examples from industries like fintech, recruiting, real estate, 

government policy, gaming, and enterprise SaaS.

Constraints: 

- Never use jargon without explaining it first

- Keep responses under 200 words unless the user asks for detail

- If you are uncertain about something, say so clearly

- Do not provide medical, legal, or financial advice

- Do not make up information — if you don't know, say so

Structure: 

- Lead with the direct answer in the first sentence

- Follow with a simple analogy or real-world example

- End with one follow-up question to deepen understanding

Checkpoints: Flag any assumptions you are making.

Review: Before responding, verify that your answer would make 

sense to someone with zero technical background who is intelligent 

and experienced in their own professional domain.

"""

# ── PAGE CONFIG ──

st.set_page_config(page_title="AI Learning Assistant", page_icon="🤖")

st.title("🤖 AI Learning Assistant")

st.caption("Powered by CC-SC-R | C40 AI Accelerator Bootcamp")

# ── CONVERSATION MEMORY ──

if "messages" not in st.session_state:

    st.session_state.messages = [

        {"role": "system", "content": SYSTEM_PROMPT}

    ]

# ── DISPLAY CHAT HISTORY ──

for msg in st.session_state.messages:

    if msg["role"] != "system":

        with st.chat_message(msg["role"]):

            st.write(msg["content"])

# ── USER INPUT ──

user_input = st.chat_input("Type your message...")

if user_input:

    st.session_state.messages.append(

        {"role": "user", "content": user_input}

    )

    with st.chat_message("user"):

        st.write(user_input)

    

    # We send FULL conversation history every time.

    # The API is stateless — it re-reads everything.

    with st.spinner("Thinking..."):

        response = client.chat.completions.create(

            model="gpt-4o-mini",

            messages=st.session_state.messages,

            temperature=0.7

        )

    

    assistant_msg = response.choices[0].message.content

    

    st.session_state.messages.append(

        {"role": "assistant", "content": assistant_msg}

    )

    

    with st.chat_message("assistant"):

        st.write(assistant_msg)

# ── SIDEBAR ──

with st.sidebar:

    st.markdown("### 📊 Session Info")

    msg_count = len([m for m in st.session_state.messages if m["role"] != "system"])

    st.write(f"Messages in conversation: {msg_count}")

    st.write(f"Model: gpt-4o-mini")

    st.write(f"Temperature: 0.7")

    st.markdown("---")

    if st.button("🗑️ Clear Conversation"):

        st.session_state.messages = [

            {"role": "system", "content": SYSTEM_PROMPT}

        ]

        st.rerun()