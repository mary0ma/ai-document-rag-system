import chromadb
from sentence_transformers import SentenceTransformer

class ModelCache:
    encoder = None

def get_encoder():
    if ModelCache.encoder is None:
        ModelCache.encoder = SentenceTransformer("all-MiniLM-L6-v2")
    return ModelCache.encoder


class VectorStore:

    def __init__(self):
        self.client = chromadb.PersistentClient(path="./chroma_db")

        self.collection = self.client.get_or_create_collection(
            name="document_system"
        )

        self.encoder = get_encoder()

    def add_chunks(self, chunks):

        flat_chunks = [
            chunk if isinstance(chunk, str) else " ".join(chunk)
            for chunk in chunks
        ]

        embeddings = self.encoder.encode(flat_chunks).tolist()

        ids = [str(i) for i in range(len(flat_chunks))]

        self.collection.add(
            ids=ids,
            documents=flat_chunks,
            embeddings=embeddings
        )

        print(f"[INFO] Stored {len(flat_chunks)} chunks in vector DB")

    def query(self, text, top_k=3):

        query_embedding = self.encoder.encode([text]).tolist()

        results = self.collection.query(
            query_embeddings=query_embedding,
            n_results=top_k
        )

        return results["documents"][0]