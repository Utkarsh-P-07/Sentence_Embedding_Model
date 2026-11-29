from __future__ import annotations

import numpy as np
from sentence_transformers import SentenceTransformer

from config import settings


class EmbeddingModel:
    def __init__(self) -> None:
        self._model: SentenceTransformer | None = None

    @property
    def is_loaded(self) -> bool:
        return self._model is not None

    def load(self) -> None:
        if self._model is None:
            self._model = SentenceTransformer(settings.MODEL_NAME)

    def encode(self, sentence: str) -> list[float]:
        self.load()
        embedding = self._model.encode(sentence, normalize_embeddings=True)
        return embedding.astype(np.float32).tolist()

    def encode_batch(self, sentences: list[str]) -> list[list[float]]:
        self.load()
        embeddings = self._model.encode(sentences, normalize_embeddings=True)
        return embeddings.astype(np.float32).tolist()

embedding_model = EmbeddingModel()
