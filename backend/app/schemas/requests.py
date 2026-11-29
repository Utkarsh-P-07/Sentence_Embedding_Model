from pydantic import BaseModel, Field, field_validator


class EmbedRequest(BaseModel):
    sentence: str = Field(..., min_length=1, description="The sentence to embed.")

    @field_validator("sentence")
    @classmethod
    def validate_sentence(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Sentence must not be blank.")
        return value


class SimilarityRequest(BaseModel):
    sentence1: str = Field(..., min_length=1, description="First sentence.")
    sentence2: str = Field(..., min_length=1, description="Second sentence.")

    @field_validator("sentence1", "sentence2")
    @classmethod
    def validate_sentence(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Sentence must not be blank.")
        return value


class SearchRequest(BaseModel):
    query: str = Field(..., min_length=1, description="The search query.")
    candidates: list[str] = Field(..., min_length=1, description="List of candidate sentences.")
    top_k: int = Field(5, ge=1, le=100, description="Number of top results to return.")

    @field_validator("query")
    @classmethod
    def validate_query(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Query must not be blank.")
        return value

    @field_validator("candidates")
    @classmethod
    def validate_candidates(cls, values: list[str]) -> list[str]:
        cleaned = [value.strip() for value in values]
        if any(not value for value in cleaned):
            raise ValueError("Candidates must not contain blank sentences.")
        return cleaned
