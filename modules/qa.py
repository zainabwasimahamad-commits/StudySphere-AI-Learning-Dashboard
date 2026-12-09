from modules.ai_helper import client


def ask_question(notes, question):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"""
        Answer using ONLY the provided study material.

        If the answer is not available, say:
        This information is not available in your study notes.

        Study Material:
        {notes}

        Student Question:
        {question}

        Give a clear and simple answer.
        """
    )

    return response.text


def ask_question_rag(question, retrieved_chunks):
    if not retrieved_chunks:
        return "Please upload a PDF and build the knowledge base first."

    context = "\n\n".join(
        f"Page {item['page']}: {item['text']}"
        for item in retrieved_chunks
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"""
        You are STUDYSPHERE AI, a study assistant.

        Answer the question using ONLY the retrieved study material.
        Do not use outside knowledge.
        If the answer is missing, say:
        This information is not available in your study notes.

        Always mention the page number(s) used.

        Study Material:
        {context}

        Student Question:
        {question}
        """
    )

    return response.text