import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)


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

                return (
                    "Gemini server is busy right now. "
                    "Please try again after a few minutes."
                )

            return f"Summary generation failed: {error}"

    return "Please try again later."