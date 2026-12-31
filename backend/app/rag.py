
import chromadb

from sentence_transformers import SentenceTransformer

from app.config import (
    CHROMA_PATH,
    COLLECTION_NAME,
    EMBEDDING_MODEL
)

print("Loading RAG embedding model...")

embedding_model = SentenceTransformer(
    EMBEDDING_MODEL
)

client = chromadb.PersistentClient(
    path=CHROMA_PATH
)

collection = client.get_collection(
    name=COLLECTION_NAME
)

def retrieve_documents(query: str, top_k: int = 3):

    query_embedding = embedding_model.encode(
        [query],
        normalize_embeddings=True
    ).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=top_k
    )

    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]
    ids = results.get("ids", [[]])[0]
    distances = results.get("distances", [[]])[0]

    retrieved = []

    for i in range(len(documents)):

        retrieved.append({
            "id": ids[i],
            "content": documents[i],
            "metadata": metadatas[i],
            "distance": distances[i]
        })

    return retrieved