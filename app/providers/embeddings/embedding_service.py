from app.providers.embeddings.factory import EmbeddingProviderFactory


class EmbeddingService:

    def __init__(self):

        self.provider = (
            EmbeddingProviderFactory.create_provider()
        )

    async def generate_embeddings( self, texts: list[str],
        task_type: str = "RETRIEVAL_DOCUMENT" ) -> list[list[float]]:

        if not texts:
            return []

        embeddings = await self.provider.embed_texts( texts, task_type=task_type )

        if len(embeddings) != len(texts):
            raise ValueError(
                "Number of embeddings does not match number of input texts"
            )

        for embedding in embeddings:
            if len(embedding) != self.provider.dimensions:
                raise ValueError(
                    f"Expected {self.provider.dimensions} dimensions, "
                    f"but received {len(embedding)}"
                )

        return embeddings

    @property
    def model_name(self) -> str:
        return self.provider.model_name

    @property
    def dimensions(self) -> int:
        return self.provider.dimensions