# API Reference

Base URL: `http://localhost:8001`

---

## GET /health

Health check.

**Response:**
```json
{
  "status": "ok",
  "model_loaded": true,
  "model_name": "all-MiniLM-L6-v2"
}
```

---

## GET /model-info

Model metadata.

**Response:**
```json
{
  "model_name": "all-MiniLM-L6-v2",
  "model_version": "1.0.0",
  "dimensions": 384,
  "max_sequence_length": 256,
  "description": "...",
  "pooling": "mean",
  "similarity_metric": "cosine"
}
```

---

## GET /evaluation-results

Return the latest saved STS Benchmark evaluation.

**Response:**
```json
{
  "model_name": "all-MiniLM-L6-v2",
  "model_version": "1.0.0",
  "dataset": "STS Benchmark",
  "split": "test",
  "num_pairs": 1379,
  "spearman_correlation": 0.820325,
  "p_value": 0.0,
  "metric": "cosine_similarity"
}
```

Returns `404` if no evaluation has been run yet.

---

## POST /embed

Generate a sentence embedding.

**Request:**
```json
{ "sentence": "The quick brown fox" }
```

**Response:**
```json
{
  "model_name": "all-MiniLM-L6-v2",
  "model_version": "1.0.0",
  "dimensions": 384
}
```

The response also includes `embedding`, an array of 384 floating-point values.

---

## POST /similarity

Compute cosine similarity between two sentences.
The returned cosine similarity score ranges from `-1` to `1`.

**Request:**
```json
{
  "sentence1": "I love machine learning",
  "sentence2": "Deep learning is fascinating"
}
```

**Response:**
```json
{
  "similarity_score": 0.763412,
  "sentence1": "I love machine learning",
  "sentence2": "Deep learning is fascinating",
  "model_name": "all-MiniLM-L6-v2",
  "model_version": "1.0.0"
}
```

---

## POST /search

Rank candidates by semantic similarity to a query.

**Request:**
```json
{
  "query": "How do neural networks work?",
  "candidates": [
    "Neural networks are inspired by the brain.",
    "The weather is sunny today.",
    "Deep learning uses multiple layers."
  ],
  "top_k": 2
}
```

**Response:**
```json
{
  "query": "How do neural networks work?",
  "results": [
    {"sentence": "Neural networks are inspired by the brain.", "score": 0.874123, "rank": 1},
    {"sentence": "Deep learning uses multiple layers.", "score": 0.812456, "rank": 2}
  ],
  "model_name": "all-MiniLM-L6-v2",
  "model_version": "1.0.0"
}
```
