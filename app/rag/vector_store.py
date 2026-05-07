from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance,
    VectorParams,
    PointStruct
)

from app.core.config import settings


class VectorStore:

    def __init__(self):
        self.client = QdrantClient(
            path="qdrant_data"
        )

        self.collection_name = settings.QDRANT_COLLECTION

    def create_collection(self):

        collections = self.client.get_collections().collections

        existing = [
            collection.name
            for collection in collections
        ]

        if self.collection_name not in existing:

            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(
                    size=384,
                    distance=Distance.COSINE
                )
            )

    def add_documents(
        self,
        chunks,
        embeddings
    ):

        points = []

        for idx, (chunk, embedding) in enumerate(
            zip(chunks, embeddings)
        ):

            points.append(
                PointStruct(
                    id=idx,
                    vector=embedding,
                    payload={
                        "text": chunk
                    }
                )
            )

        self.client.upsert(
            collection_name=self.collection_name,
            points=points
        )