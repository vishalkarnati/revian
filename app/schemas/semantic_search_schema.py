from pydantic import BaseModel


class SemanticSearchResult(BaseModel):
    chunk_id: int
    document_id: int
    chunk_index: int
    chunk_text: str
    page_number: int | None
    model_name: str
    dimensions: int
    distance: float


class SemanticSearchResponse(BaseModel):
    query: str
    total_results: int
    results: list[SemanticSearchResult]