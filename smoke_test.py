"""Exercise PDF retrieval with local test doubles and no API requests."""
import tempfile
from pathlib import Path
from unittest.mock import patch
from langchain_core.embeddings import DeterministicFakeEmbedding
from langchain_core.language_models.fake_chat_models import FakeListChatModel
from generate_pdf import create_pdf
import rag_engine

def check():
    with tempfile.TemporaryDirectory() as folder:
        path = str(Path(folder) / "brief.pdf")
        create_pdf(path)
        with patch.object(rag_engine, "OPENROUTER_API_KEY", "offline-test"), patch.object(
            rag_engine, "OpenRouterEmbeddings", return_value=DeterministicFakeEmbedding(size=32)
        ), patch.object(rag_engine, "ChatOpenAI", return_value=FakeListChatModel(responses=["test response"])):
            engine = rag_engine.RAG_Engine(path)
            assert len(engine.documents) >= 1
            assert engine.vector_store.similarity_search("database", k=1)
            assert engine.query("Which database is used?") == "test response"
            print("Offline PDF ingestion, FAISS lookup and chain execution passed.")

if __name__ == "__main__":
    check()
