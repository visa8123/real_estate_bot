import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# Local environment first
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Cloud secrets fallback
if not GROQ_API_KEY:
    try:
        GROQ_API_KEY = st.secrets["GROQ_API_KEY"]
    except (KeyError, FileNotFoundError):
        GROQ_API_KEY = None

if not GROQ_API_KEY:
    raise ValueError("Groq API key is missing!")

MODEL_NAME = "openai/gpt-oss-20b"
TEMPERATURE = 0.3