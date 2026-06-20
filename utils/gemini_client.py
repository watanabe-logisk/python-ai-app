import os
import google.generativeai as genai
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

MODEL_NAME = "gemini-2.5-flash"


def get_api_key() -> str:
    if "gemini_api_key" in st.session_state and st.session_state.gemini_api_key:
        return st.session_state.gemini_api_key
    return os.getenv("GEMINI_API_KEY", "")


def stream_response(prompt: str):
    api_key = get_api_key()
    if not api_key:
        raise ValueError("API キーが設定されていません。サイドバーから設定してください。")
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(MODEL_NAME)
    response = model.generate_content(prompt, stream=True)
    for chunk in response:
        if chunk.text:
            yield chunk.text
