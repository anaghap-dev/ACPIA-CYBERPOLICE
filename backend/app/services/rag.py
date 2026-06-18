import hashlib
import math
from typing import Iterable
from app.core.config import settings


class HashEmbeddingFunction:
    """Small deterministic embedding for an offline synthetic-data demo."""

    @staticmethod
    def name() -> str:
        return "acpia_hash_embedding"

    def get_config(self) -> dict:
        return {"dimensions": 96}

    @staticmethod
    def build_from_config(config: dict) -> "HashEmbeddingFunction":
        return HashEmbeddingFunction()

    def __call__(self, input: list[str]) -> list[list[float]]:
        return [self._embed(text) for text in input]

    def embed_query(self, input: list[str]) -> list[list[float]]:
        return self(input)

    @staticmethod
    def _embed(text: str, dimensions: int = 96) -> list[float]:
        vector = [0.0] * dimensions
        for token in text.lower().split():
            digest = hashlib.sha256(token.encode("utf-8")).digest()
            index = int.from_bytes(digest[:4], "big") % dimensions
            vector[index] += 1.0 if digest[4] % 2 else -1.0
        norm = math.sqrt(sum(value * value for value in vector)) or 1.0
        return [value / norm for value in vector]


class RAGService:
    def __init__(self):
        self.collection = None
        self.error = None
        try:
            import chromadb
            client = chromadb.PersistentClient(path=settings.chroma_path)
            self.collection = client.get_or_create_collection(
                "acpia_evidence",
                embedding_function=HashEmbeddingFunction(),
                metadata={"description": "Synthetic ACPIA evidence retrieval"},
            )
        except Exception as exc:
            self.error = str(exc)

    def index(self, records: Iterable[dict]) -> int:
        records = list(records)
        if not self.collection or not records:
            return 0
        ids = [str(item["id"]) for item in records]
        documents = [str(item.get("content", "")) for item in records]
        metadatas = [{
            "source": str(item.get("source", "")),
            "risk_level": str(item.get("risk_level", "Low")),
            "timestamp": str(item.get("timestamp", "")),
        } for item in records]
        self.collection.upsert(ids=ids, documents=documents, metadatas=metadatas)
        return len(ids)

    def retrieve(self, query: str, limit: int = 5) -> list[dict]:
        count = self.collection.count() if self.collection else 0
        if count == 0:
            return []
        result = self.collection.query(query_texts=[query], n_results=min(limit, count))
        return [{
            "evidence_id": result["ids"][0][index],
            "content": result["documents"][0][index],
            "metadata": result["metadatas"][0][index],
            "distance": result.get("distances", [[None]])[0][index],
        } for index in range(len(result["ids"][0]))]


rag_service = RAGService()
