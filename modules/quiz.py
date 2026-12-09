import json
from modules.ai_helper import client

def generate_quiz(text):
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=f"""
            Create 5 multiple-choice questions from these study notes.

            Return ONLY valid JSON in this exact format:
            [
              {{
                "question": "Question here?",
                "options": ["A", "B", "C", "D"],
                "answer": "Correct option",
                "explanation": "Short explanation"
              }}
            ]

            Study Notes:
            {text}
            """
        )

        return json.loads(response.text)

    except Exception as e:
        return f"Quiz generation failed: {e}"