import ollama


def get_embedding(text):
    response = ollama.embeddings(
        model="nomic-embed-text:v1.5",
        prompt=text
    )
    return response["embedding"]
