import streamlit as st
import json

with open("intents.json") as f:
    intents = json.load(f)

st.title("Devil")

if "messages" not in st.session_state:
    st.session_state.messages = []

user_input = st.text_input("You:")

if st.button("Send"):

    response = "Sorry, I don't understand that."

    for intent in intents.values():
        for pattern in intent["patterns"]:
            if pattern.lower() in user_input.lower():
                response = intent["response"]

    st.session_state.messages.append(
        ("You", user_input)
    )

    st.session_state.messages.append(
        ("devil", response)
    )

for sender, msg in st.session_state.messages:
    st.write(f"**{sender}:** {msg}")