from app.ai.embeddings.factory import EmbeddingProviderFactory


class EmbeddingService:

    def __init__(self):

        self.provider = (
            EmbeddingProviderFactory.create_provider()
        )

    async def generate_embeddings( self, texts: list[str] ) -> list[list[float]]:

        if not texts:
            return []

        # Generate embeddings using the configured provider
        embeddings = await self.provider.embed_texts(texts)

        # Validate number of embeddings
        if len(embeddings) != len(texts):
            raise ValueError(
                "Number of embeddings does not match number of input texts"
            )

        # Validate embedding dimensions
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