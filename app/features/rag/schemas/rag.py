from pydantic import BaseModel, Field
from typing import Optional, List


# User Request Schema
class RAGRequest(BaseModel):

    question: str = Field(
        ...,
        min_length=3,
        description="Question asked by the user"
    )

    provider: str = Field(
        default="gemini",
        description="LLM provider to use (gemini or qwen)"
    )

    top_k: int = Field(
        default=5,
        ge=1,
        le=20,
        description="Number of relevant document chunks to retrieve"
    )


# Source Document Schema
class RAGSource(BaseModel):

    document_name: str

    chunk_id: Optional[int] = None

    page_number: Optional[int] = None

    similarity_score: Optional[float] = None


# API Response Schema
class RAGResponse(BaseModel):

    question: str

    answer: str

    provider: str

    sources: List[RAGSource] = Field(default_factory=list)