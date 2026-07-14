# AI Multiverse - Upgraded Chatbot

A Streamlit chatbot with an improved messaging UI, connected to the Google Gemini API.

## Features
- Personality selector and intensity slider moved to sidebar
- 4 new creative personalities added (college student, mafia boss, fitness coach, hacker)
- Intensity slider (1-10) controls how exaggerated the AI's personality is
- Native chat bubble UI using st.chat_message()
- Dynamic avatar emojis that change based on selected personality

## Assignment
MirAI School of Technology - Virtual Summer Internship 2026
"AI Builder" Track - Assignment 2: Upgrading the AI Multiverse

## How to run
1. Install dependencies: pip install streamlit google-generativeai python-dotenv
2. Add your Gemini API key to a .env file: GEMINI_API_KEY=your_key_here
3. Run: streamlit run app.py
