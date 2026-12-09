import os
import time
import streamlit as st
from google import genai

# Get API key from Streamlit Cloud Secrets or local .env
try:
    GOOGLE_API_KEY = st.secrets["GOOGLE_API_KEY"]
except Exception:
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY is missing. Please configure Streamlit Secrets.")

client = genai.Client(api_key=GOOGLE_API_KEY)


def generate_summary(text):

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=f"""
                Create a clear and simple summary of these study notes.
                Use headings and bullet points.
                Keep important information.

                Notes:
                {text}
                """
            )

            return response.text

        except Exception as e:
            error = str(e)

            if "503" in error or "UNAVAILABLE" in error:
                if attempt < 2:
                    time.sleep(5)
                    continue

                return "Gemini server is busy. Please try again later."

            return f"Summary generation failed: {error}"

    return "Please try again later."