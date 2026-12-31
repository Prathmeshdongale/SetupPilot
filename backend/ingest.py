
import json
import os

import chromadb
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv

load_dotenv()

DATA_PATH = "data/road_rules.json"

DB_PATH = os.getenv("CHROMA_PATH", "./chroma_db")
COLLECTION_NAME = os.getenv(
    "COLLECTION_NAME",
    "engineering_rules"
)

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "sentence-transformers/all-MiniLM-L6-v2"
)

def ingest_documents():

    print("Loading engineering dataset...")

    with open(DATA_PATH, "r", encoding="utf-8") as file:
        documents = json.load(file)

    print("Loading embedding model...")

    model = SentenceTransformer(EMBEDDING_MODEL)

    client = chromadb.PersistentClient(path=DB_PATH)

    # Recreate collection to avoid duplicate records
    try:
        client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass

    collection = client.create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )

    ids = []
    texts = []
    metadatas = []

    for doc in documents:

        ids.append(doc["id"])

        texts.append(
            doc["title"] + ". " + doc["content"]
        )

        metadatas.append({
            "topic": doc["topic"],
            "title": doc["title"],
            "source": doc["source"]
        })

    print("Creating embeddings...")

    embeddings = model.encode(
        texts,
        normalize_embeddings=True
    ).tolist()

    collection.add(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print("RAG ingestion completed!")
    print("Documents indexed:", len(ids))

if __name__ == "__main__":
    ingest_documents()