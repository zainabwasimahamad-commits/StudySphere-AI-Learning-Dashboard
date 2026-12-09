from modules.ai_helper import client
import json


def generate_flashcards(text):

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=f"""
            Create 8 educational flashcards from these study notes.

            Return ONLY valid JSON in this format:

            [
                {{
                    "question": "What is Artificial Intelligence?",
                    "answer": "AI enables machines to perform tasks requiring human intelligence."
                }}
            ]

            Rules:
            - Create exactly 8 flashcards.
            - Questions must be clear.
            - Answers must be short and easy.
            - Use only information from the notes.
            - Return valid JSON only.

            Study Notes:
            {text}
            """
        )

        result = json.loads(response.text)
        return result

    except Exception as e:
        return f"Flashcard generation failed: {e}"