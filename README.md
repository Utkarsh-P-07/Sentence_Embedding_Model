# Sentence Embedding Model

A full-stack application for sentence embeddings, semantic similarity, and semantic search powered by Sentence-BERT (`all-MiniLM-L6-v2`).

## Tech Stack

- **Model**: all-MiniLM-L6-v2 (Sentence-BERT via HuggingFace `sentence-transformers`)
- **Backend**: Python 3.11 + FastAPI + Uvicorn
- **Frontend**: React + React Router + Vite + Tailwind CSS + Axios
- **Evaluation**: STS Benchmark + Spearman correlation

## Project Structure

```
Sentence_Embedding_Model/
├── backend/           # FastAPI backend
│   ├── app/           # Application code
│   ├── evaluation/    # STS Benchmark evaluation
│   ├── config.py      # App configuration
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/          # React frontend
│   └── src/
│       ├── components/
│       └── api/
├── docs/              # Documentation
└── README.md
```

## Setup

### Backend

```bash
cd backend
python -m venv .venv
```

Activate the virtual environment, then install the backend dependencies:

```powershell
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS or Linux:

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
```

The requirements install CPU-only PyTorch. The sentence-transformer model is downloaded from Hugging Face on first startup and cached for later runs.

Start the API:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8001
```

The API will be available at http://localhost:8001.
Swagger docs are at http://localhost:8001/docs.

### Frontend

Requires Node.js 20.19+ or 22.12+.

```bash
cd frontend
npm ci
npm run dev
```

The app will be available at http://localhost:5173
By default, the frontend connects to `http://127.0.0.1:8001`. Set `VITE_API_URL` in a `frontend/.env` file to use a different backend URL, for example:

```env
VITE_API_URL=http://localhost:8001
```

### Docker (Backend only)

```bash
cd backend
docker build -t sentence-embedding-api .
docker run -p 8001:8001 sentence-embedding-api
```

The container downloads the model from Hugging Face on first startup, so it needs internet access initially.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /health | Health check |
| GET | /model-info | Model metadata |
| GET | /evaluation-results | Latest saved STS evaluation results |
| POST | /embed | Generate sentence embedding |
| POST | /similarity | Compute cosine similarity |
| POST | /search | Semantic search over candidates |

See `docs/api_reference.md` for full details.

## Evaluation

Run STS Benchmark evaluation:

```bash
cd backend
python -m evaluation.evaluate_sts
```

Results are saved to `backend/evaluation/results/sts_results.json`.
The Evaluation Dashboard displays the latest saved result.

## Tests

Run backend unit tests:

```bash
cd backend
python -m unittest discover -s tests -v
```

Run frontend checks:

```bash
cd frontend
npm run lint
npm run build
```

## Features

- **Embedding Generation**: Convert any sentence to a 384-dimensional dense vector
- **Semantic Similarity**: Compare two sentences and get a cosine similarity score (-1 to 1)
- **Semantic Search**: Rank a list of candidate sentences by relevance to a query
- **Evaluation Dashboard**: View model performance on STS Benchmark
- **Model Card**: Full model documentation
