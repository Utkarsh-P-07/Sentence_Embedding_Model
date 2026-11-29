import asyncio
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from fastapi import HTTPException

from app.routers import evaluation


class EvaluationRouterTests(unittest.TestCase):
    def test_returns_saved_evaluation_results(self):
        results = {
            "model_name": "all-MiniLM-L6-v2",
            "model_version": "1.0.0",
            "dataset": "STS Benchmark",
            "split": "test",
            "num_pairs": 1379,
            "spearman_correlation": 0.82,
            "p_value": 0.0,
            "metric": "cosine_similarity",
        }

        with tempfile.TemporaryDirectory() as directory:
            results_path = Path(directory) / "sts_results.json"
            results_path.write_text(json.dumps(results), encoding="utf-8")
            with patch.object(evaluation, "RESULTS_PATH", results_path):
                actual = asyncio.run(evaluation.get_evaluation_results())

        self.assertEqual(actual, results)

    def test_returns_not_found_when_results_do_not_exist(self):
        with tempfile.TemporaryDirectory() as directory:
            results_path = Path(directory) / "missing.json"
            with patch.object(evaluation, "RESULTS_PATH", results_path):
                with self.assertRaises(HTTPException) as error:
                    asyncio.run(evaluation.get_evaluation_results())

        self.assertEqual(error.exception.status_code, 404)


if __name__ == "__main__":
    unittest.main()
