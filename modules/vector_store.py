import os
import json
import numpy as np
from modules.ai_helper import client

MODEL = "gemini-embedding-001"
DB_FOLDER = "vector_database"

os.makedirs(DB_FOLDER, exist_ok=True)


def create_chunks(pages, chunk_size=800, overlap=100):
    chunks = []

    for page_number, text in enumerate(pages, start=1):
        text = text.strip()

        start = 0
        while start < len(text):
            end = start + chunk_size

            chunk = text[start:end].strip()

            if chunk:
                chunks.append({
                    "text": chunk,
                    "page": page_number
                })

            start += chunk_size - overlap

    return chunks


def get_embeddings(texts):
    response = client.models.embed_content(
        model=MODEL,
        contents=texts
    )

    return np.array(
        [item.values for item in response.embeddings],
        dtype=np.float32
    )


def build_index(pages):
    chunks = create_chunks(pages)

    if not chunks:
        return False

    texts = [item["text"] for item in chunks]

    embeddings = get_embeddings(texts)

    np.save(
        os.path.join(DB_FOLDER, "embeddings.npy"),
        embeddings
    )

    with open(
        os.path.join(DB_FOLDER, "chunks.json"),
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(chunks, file, ensure_ascii=False, indent=2)

    return True


def search_index(question, top_k=4):
    embedding_path = os.path.join(DB_FOLDER, "embeddings.npy")
    chunks_path = os.path.join(DB_FOLDER, "chunks.json")

    if not os.path.exists(embedding_path):
        return []

    embeddings = np.load(embedding_path)

    with open(chunks_path, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    question_embedding = get_embeddings([question])[0]

    scores = np.dot(embeddings, question_embedding) / (
        np.linalg.norm(embeddings, axis=1) *
        np.linalg.norm(question_embedding) + 1e-10
    )

    best_indices = np.argsort(scores)[::-1][:top_k]

    results = []

    for index in best_indices:
        results.append({
            "text": chunks[index]["text"],
            "page": chunks[index]["page"],
            "score": float(scores[index])
        })

    return results
