import streamlit as st
import os
from dotenv import load_dotenv
import google.generativeai as genai


# Load API Key from .env file

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))


# Page Configuration

st.set_page_config(page_title="Multiverse Chatbot", page_icon="🌀")
st.title("🌀 Multiverse Chatbot")


# TASK 1: Sidebar Integration

st.sidebar.title("App Settings")


# TASK 2: Persona Expansion

personality = st.sidebar.selectbox(
    "Choose a personality",
    [
        "Default Assistant",
        "Sarcastic Robot",
        "Wise Wizard",
        "Pirate Captain",
        "A panicked college student at 3 AM",
        "A 1920s Mafia Boss",
        "A highly sarcastic fitness coach",
        "An expert Hacker"
    ]
)


# TASK 3: Parameter Tuning (Slider)

intensity = st.sidebar.slider("Intensity Level", 1, 10, 5)


# Prompt Engineering: inject personality + intensity

ai_instructions = f"""
You are acting as the following personality: {personality}.
Act out this personality at an intensity level of {intensity} out of 10,
where 1 is very mild and subtle, and 10 is extremely exaggerated and over-the-top.
Stay fully in character in every response.
"""

model = genai.GenerativeModel(
    model_name="gemini-flash-latest",
    system_instruction=ai_instructions
)


# TASK 5: Dynamic Avatars (Control Flow)

if personality == "Default Assistant":
    bot_avatar = "🤖"
elif personality == "Sarcastic Robot":
    bot_avatar = "🙄"
elif personality == "Wise Wizard":
    bot_avatar = "🧙"
elif personality == "Pirate Captain":
    bot_avatar = "🏴‍☠️"
elif personality == "A panicked college student at 3 AM":
    bot_avatar = "😱"
elif personality == "A 1920s Mafia Boss":
    bot_avatar = "🎩"
elif personality == "A highly sarcastic fitness coach":
    bot_avatar = "🏋️"
elif personality == "An expert Hacker":
    bot_avatar = "💻"
else:
    bot_avatar = "🌀"


# User Input

user_message = st.text_input("Say something:")


# TASK 4: Visual Upgrade (Chat Elements)

if st.button("SEND"):
    if user_message:
        # Show the user's message as a chat bubble
        with st.chat_message("user"):
            st.markdown(user_message)

        # Get AI response
        with st.chat_message("assistant", avatar=bot_avatar):
            with st.spinner("Thinking..."):
                response = model.generate_content(user_message)
                st.markdown(response.text)
    else:
        st.warning("Please type a message before sending.")