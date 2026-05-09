from rag.db import db
from rag.embedding import get_embedding
from pypdf import PdfReader
from chromadb import PersistentClient


def ingest_pdf(file_path):
    print("🔥 ingest_pdf called")

    # 🔹 Reset DB
    collection = db.reset_collection()

    reader = PdfReader(file_path)

    full_text = ""
    for page in reader.pages:
        full_text += page.extract_text()

    # 🔹 Split text
    chunks = split_text(full_text)

    # 🔹 Add to DB
    # print("\n📦 STORED CHUNKS:")
    for i, chunk in enumerate(chunks):
        # print(f"\n--- Chunk {i} ---\n{chunk}")
        embedding = get_embedding(chunk)

        collection.add(
            documents=[chunk],
            embeddings=[embedding],
            ids=[f"doc_{i}"]
        )

    print("✅ Resume ingested successfully")


def split_text(text, chunk_size=300, overlap=50):
    chunks = []

    for i in range(0, len(text), chunk_size - overlap):
        chunk = text[i:i + chunk_size]
        chunks.append(chunk)

    return chunks
