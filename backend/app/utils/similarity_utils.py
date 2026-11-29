import numpy as np


def cosine_similarity(v1: list[float], v2: list[float]) -> float:
    """Compute cosine similarity between two vectors."""
    a = np.array(v1, dtype=np.float32)
    b = np.array(v2, dtype=np.float32)
    if a.shape != b.shape:
        raise ValueError("Embedding vectors must have the same dimensions.")
    if a.size == 0:
        return 0.0
    if not np.all(np.isfinite(a)) or not np.all(np.isfinite(b)):
        raise ValueError("Embedding vectors must contain only finite values.")
    norm_a = np.linalg.norm(a)
    norm_b = np.linalg.norm(b)
    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0
    return float(np.clip(np.dot(a, b) / (norm_a * norm_b), -1.0, 1.0))


def rank_by_similarity(
    query_emb: list[float],
    candidate_embs: list[list[float]],
    candidates: list[str],
) -> list[dict]:
    """Rank candidates by cosine similarity to the query embedding."""
    if len(candidate_embs) != len(candidates):
        raise ValueError("Candidate embeddings and candidate sentences must have the same length.")

    scored = []
    for cand_emb, cand_text in zip(candidate_embs, candidates):
        score = cosine_similarity(query_emb, cand_emb)
        scored.append({"sentence": cand_text, "score": round(score, 6), "rank": 0})

    # Sort descending by score
    scored.sort(key=lambda x: x["score"], reverse=True)

    # Assign ranks
    for rank, item in enumerate(scored, start=1):
        item["rank"] = rank

    return scored
