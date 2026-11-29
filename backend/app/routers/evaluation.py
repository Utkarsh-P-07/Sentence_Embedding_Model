import json
from pathlib import Path

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, ConfigDict

router = APIRouter()
RESULTS_PATH = Path(__file__).resolve().parents[2] / "evaluation" / "results" / "sts_results.json"


class EvaluationResults(BaseModel):
    model_config = ConfigDict(protected_namespaces=())

    model_name: str
    model_version: str
    dataset: str
    split: str
    num_pairs: int
    spearman_correlation: float
    p_value: float
    metric: str


@router.get("/evaluation-results", response_model=EvaluationResults)
async def get_evaluation_results():
    try:
        with RESULTS_PATH.open(encoding="utf-8") as results_file:
            results = json.load(results_file)
    except FileNotFoundError as error:
        raise HTTPException(
            status_code=404,
            detail="No evaluation results found. Run the STS evaluation to generate them.",
        ) from error
    except json.JSONDecodeError as error:
        raise HTTPException(
            status_code=500,
            detail="The saved evaluation results are invalid.",
        ) from error

    return results
