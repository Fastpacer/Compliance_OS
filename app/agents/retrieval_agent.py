from app.rag.retriever import Retriever


class RetrievalAgent:

    def __init__(self):

        self.retriever = Retriever()

    def retrieve_context(
        self,
        query: str
    ):

        retrieved_chunks = self.retriever.retrieve(
            query=query
        )

        return retrieved_chunks