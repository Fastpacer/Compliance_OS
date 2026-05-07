from app.rag.ingest import PDFIngestor
from app.rag.chunking import TextChunker
from app.rag.embeddings import EmbeddingModel
from app.rag.vector_store import VectorStore


class DocumentIndexer:

    def __init__(self):

        self.ingestor = PDFIngestor()

        self.chunker = TextChunker()

        self.embedding_model = EmbeddingModel()

        self.vector_store = VectorStore()

    def index_pdf(self, pdf_path: str):

        print("\n[1] Extracting text from PDF...")

        text = self.ingestor.extract_text(pdf_path)

        print(f"Extracted {len(text)} characters.")

        print("\n[2] Splitting text into chunks...")

        chunks = self.chunker.split_text(text)

        print(f"Generated {len(chunks)} chunks.")

        print("\n[3] Generating embeddings...")

        embeddings = self.embedding_model.encode(chunks)

        print(f"Generated {len(embeddings)} embeddings.")

        print("\n[4] Creating Qdrant collection...")

        self.vector_store.create_collection()

        print("\n[5] Storing vectors in Qdrant...")

        self.vector_store.add_documents(
            chunks=chunks,
            embeddings=embeddings
        )

        print("\nDocument indexing complete.")


if __name__ == "__main__":

    pdf_path = "C:\\Projects\\Compliance_OS\\data\\raw\\privacy-policy-template.pdf"

    indexer = DocumentIndexer()

    indexer.index_pdf(pdf_path)