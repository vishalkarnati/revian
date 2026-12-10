from enum import Enum
from pydantic import BaseModel, Field


class RetrievalType(str, Enum):

    SQL = "sql"
    RAG = "rag"
    HYBRID = "hybrid"
    NONE = "none"


class RetrievalScope(str, Enum):

    CURRENT_CUSTOMER = "current_customer"
    SPECIFIC_CUSTOMER = "specific_customer"
    MULTIPLE_CUSTOMERS = "multiple_customers"
    GLOBAL = "global"
    NONE = "none"


class QueryClassification(BaseModel):

    retrieval_type: RetrievalType = Field(
        description="Retrieval method required for answering the query."
    )

    scope: RetrievalScope = Field(
        description="Data scope required for retrieval."
    )

    requires_customer_resolution: bool = Field(
        default=False,
        description="Whether customer identification is required."
    )

    requires_clarification: bool = Field(
        default=False,
        description="Whether clarification is required before retrieval."
    )

    reason: str = Field(
        description="Reason behind the classification."
    )