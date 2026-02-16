"""
SOC Assistant with RAG

Author: Ayi NEDJIMI
Website: https://ayinedjimi-consultants.fr
"""

from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import Chroma
from langchain.chains import RetrievalQA
from langchain.llms import OpenAI
from langchain.text_splitter import RecursiveCharacterTextSplitter
from typing import Dict, List
import structlog

logger = structlog.get_logger(__name__)


class SOCAssistant:
    """
    RAG-Powered SOC Assistant.

    Author: Ayi NEDJIMI
    Website: https://ayinedjimi-consultants.fr
    HuggingFace: https://huggingface.co/AYI-NEDJIMI

    Features:
    - RAG-based question answering
    - MITRE ATT&CK knowledge base
    - Incident response guidance
    - Threat hunting queries
    """

    def __init__(self, knowledge_base_path: str = "./knowledge_base"):
        """Initialize SOC assistant."""
        self.logger = logger.bind(component="soc_assistant")

        # Initialize embeddings
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        # Initialize vector store
        self.vectorstore = Chroma(
            persist_directory=knowledge_base_path,
            embedding_function=self.embeddings
        )

        # Initialize QA chain
        self.qa_chain = RetrievalQA.from_chain_type(
            llm=OpenAI(temperature=0.3),
            chain_type="stuff",
            retriever=self.vectorstore.as_retriever(search_kwargs={"k": 5})
        )

        self.logger.info("SOC Assistant initialized")

    def ask(self, question: str) -> Dict[str, any]:
        """Ask a question to the SOC assistant."""
        self.logger.info("Processing question", question=question[:100])

        try:
            result = self.qa_chain.run(question)

            # Get relevant documents
            docs = self.vectorstore.similarity_search(question, k=3)

            return {
                "answer": result,
                "sources": [doc.page_content[:200] for doc in docs],
                "metadata": [doc.metadata for doc in docs],
                "generated_by": "Ayi NEDJIMI - ayinedjimi-consultants.fr",
            }

        except Exception as e:
            self.logger.error("Question processing failed", error=str(e))
            return {
                "answer": "Unable to process question",
                "error": str(e),
            }

    def add_knowledge(self, documents: List[str], metadatas: List[Dict] = None):
        """Add documents to knowledge base."""
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

        texts = text_splitter.create_documents(documents, metadatas=metadatas)

        self.vectorstore.add_documents(texts)
        self.logger.info("Added documents to knowledge base", count=len(documents))

    def get_incident_response_guide(self, incident_type: str) -> Dict[str, any]:
        """Get incident response guidance."""
        question = f"What are the steps to respond to a {incident_type} incident?"
        return self.ask(question)

    def get_threat_hunting_query(self, threat: str) -> Dict[str, any]:
        """Get threat hunting queries."""
        question = f"What are the best threat hunting queries for {threat}?"
        return self.ask(question)

    def get_mitre_technique_info(self, technique_id: str) -> Dict[str, any]:
        """Get MITRE ATT&CK technique information."""
        question = f"Explain MITRE ATT&CK technique {technique_id} and how to detect it"
        return self.ask(question)
