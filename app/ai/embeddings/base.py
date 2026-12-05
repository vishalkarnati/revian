from abc import ABC, abstractmethod
from typing import List


class EmbeddingProvider(ABC):

    @property
    @abstractmethod
    def model_name(self) -> str:
        pass

    @property
    @abstractmethod
    def dimensions(self) -> int:
        pass

    @abstractmethod
    async def embed_texts(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for a list of text inputs.

        Returns:
            A list of numerical vectors.
        """
        pass