from pydantic import BaseModel


class EmbeddingGenerationResponse(BaseModel):
    message: str
    processed_chunks: int
    model_name: str
    dimensions: int