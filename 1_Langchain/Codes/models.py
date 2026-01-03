"""
ore data models for the RAG application.

This module contains the data classes and models used throughout the RAG system,
including Document, QueryResult, and RAGConfig models as specified in the design.
"""

import hashlib
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass
class Document:
    """
    Represents a document or document chunk in the RAG system.

    Attributes:
        content: The text content of the document
        metadata: Additional metadata about the document
        source: The source file or location of the document
        chunk_id: Unique identifier for the document chunk (auto-generated if not provided)
    """
    content: str
    metadata: Dict[str, Any]
    source: str
    chunk_id: Optional[str] = None

    def __post_init__(self):
        """Generate chunk_id if not provided."""
        if not self.chunk_id:
            # Generate a unique chunk ID based on content hash
            content_hash = hashlib.md5(self.content.encode('utf-8')).hexdigest()
            self.chunk_id = content_hash[:8]


@dataclass
class QueryResult:
    """
    Represents the result of a query to the RAG system.

    Attributes:
        query: The original user query
        answer: The generated response
        sources: List of source documents used to generate the answer
        confidence_score: Confidence score for the answer (0.0 to 1.0)
        processing_time: Time taken to process the query in seconds
    """
    query: str
    answer: str
    sources: List[Document]
    confidence_score: float
    processing_time: float

    def __post_init__(self):
        """Validate confidence score is within valid range."""
        if not 0.0 <= self.confidence_score <= 1.0:
            raise ValueError("Confidence score must be between 0.0 and 1.0")


@dataclass
class RAGConfig:
    """
    Configuration settings for the RAG application.

    Contains default settings for Ollama integration, vector store configuration,
    and document processing parameters.
    """
    # Ollama configuration
    ollama_base_url: str = "http://localhost:11434"
    model_name: str = "gemma2:2b"

    # Document processing configuration
    chunk_size: int = 1000
    chunk_overlap: int = 200

    # Retrieval configuration
    max_retrieval_docs: int = 5

    # Vector store configuration
    vector_store_path: str = "./chroma_db"
    collection_name: str = "rag_documents"

    # Performance settings
    batch_size: int = 32
    embedding_timeout: int = 30

    # Logging configuration
    log_level: str = "INFO"
    enable_progress_tracking: bool = True

    def __post_init__(self):
        """Validate configuration parameters."""
        if self.chunk_size <= 0:
            raise ValueError("Chunk size must be positive")
        if self.chunk_overlap < 0:
            raise ValueError("Chunk overlap cannot be negative")
        if self.chunk_overlap >= self.chunk_size:
            raise ValueError("Chunk overlap must be less than chunk size")
        if self.max_retrieval_docs <= 0:
            raise ValueError("Max retrieval docs must be positive")
        if self.batch_size <= 0:
            raise ValueError("Batch size must be positive")
        if self.embedding_timeout <= 0:
            raise ValueError("Embedding timeout must be positive")
