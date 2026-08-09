"""
app.py
Streamlit UI for the AI-Powered Learning Path Generator.
Run with: streamlit run app.py
"""

import streamlit as st
from utils import generate_learning_path
import config

st.set_page_config(
    page_title="AI Learning Path Generator",
    page_icon="📘",
    layout="centered",
)

st.title("📘 AI-Powered Learning Path Generator")
st.write(
    "Enter your learning goal below, and this app will generate a "
    "personalized, day-wise study plan using **Google Gemini AI**."
)

# ---------------- Sidebar: API key ----------------
st.sidebar.header("🔑 Settings")

default_key = config.GEMINI_API_KEY
api_key = st.sidebar.text_input(
    "Gemini API Key",
    value=default_key,
    type="password",
    help="Paste your Gemini API key here, or set it once in config.py",
)

st.sidebar.markdown(
    "[Get a free Gemini API key](https://aistudio.google.com/)"
)

# ---------------- Main: user input ----------------
goal = st.text_area(
    "🎯 What do you want to learn?",
    placeholder="e.g. I want to learn Python basics in 5 days",
    height=100,
)

generate_btn = st.button("✨ Generate Learning Path", type="primary")

# ---------------- Output ----------------
if generate_btn:
    if not api_key:
        st.error("Please enter your Gemini API key in the sidebar.")
    elif not goal.strip():
        st.error("Please enter a learning goal.")
    else:
        with st.spinner("Generating your personalized learning path..."):
            result = generate_learning_path(goal, api_key)
        st.markdown("---")
        st.subheader("📋 Your Personalized Learning Path")
        st.markdown(result)

st.markdown("---")
st.caption("Built with Streamlit + Gemini AI • MCP Mega Workshop Project")
