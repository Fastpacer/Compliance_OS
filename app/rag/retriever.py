from app.rag.embeddings import EmbeddingModel
from app.rag.vector_store import VectorStore
from app.core.config import settings


class Retriever:

    def __init__(self):

        self.embedding_model = EmbeddingModel()

        self.vector_store = VectorStore()

    def retrieve(
        self,
        query: str,
        limit: int = 5
    ):

        query_embedding = self.embedding_model.encode(
            [query]
        )[0]

        results = self.vector_store.client.query_points(
            collection_name=settings.QDRANT_COLLECTION,
            query=query_embedding,
            limit=limit
        )

        return [
            point.payload["text"]
            for point in results.points
        ]