from pydantic import BaseModel, Field
from typing import Any


class SQLRequest(BaseModel):

    question: str = Field(
        ...,
        min_length=3,
        description="Natural language business question"
    )

    provider: str = Field(
        default="gemini",
        description="LLM provider used for SQL generation"
    )

    max_rows: int = Field(
        default=100,
        ge=1,
        le=1000,
        description="Maximum number of rows to retrieve"
    )


class SQLResponse(BaseModel):

    question: str

    generated_sql: str

    columns: list[str]

    rows: list[dict[str, Any]]

    row_count: int

    answer: str

    provider: str