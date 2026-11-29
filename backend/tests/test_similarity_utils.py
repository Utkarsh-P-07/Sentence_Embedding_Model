import unittest

from app.utils.similarity_utils import cosine_similarity, rank_by_similarity


class SimilarityUtilsTests(unittest.TestCase):
    def test_cosine_similarity_covers_parallel_orthogonal_and_opposite_vectors(self):
        self.assertAlmostEqual(cosine_similarity([1, 0], [1, 0]), 1.0)
        self.assertAlmostEqual(cosine_similarity([1, 0], [0, 1]), 0.0)
        self.assertAlmostEqual(cosine_similarity([1, 0], [-1, 0]), -1.0)

    def test_cosine_similarity_returns_zero_for_zero_vectors(self):
        self.assertEqual(cosine_similarity([0, 0], [1, 0]), 0.0)

    def test_cosine_similarity_rejects_mismatched_dimensions(self):
        with self.assertRaises(ValueError):
            cosine_similarity([1, 0], [1, 0, 0])

    def test_cosine_similarity_rejects_non_finite_values(self):
        with self.assertRaises(ValueError):
            cosine_similarity([float("nan"), 0], [1, 0])

    def test_rank_by_similarity_returns_descending_scores_and_ranks(self):
        results = rank_by_similarity(
            [1, 0],
            [[0, 1], [1, 0], [-1, 0]],
            ["orthogonal", "match", "opposite"],
        )

        self.assertEqual(
            [(result["sentence"], result["rank"]) for result in results],
            [("match", 1), ("orthogonal", 2), ("opposite", 3)],
        )
        self.assertEqual(
            [result["score"] for result in results],
            [1.0, 0.0, -1.0],
        )

    def test_rank_by_similarity_rejects_mismatched_inputs(self):
        with self.assertRaises(ValueError):
            rank_by_similarity([1, 0], [[1, 0]], ["match", "extra"])


if __name__ == "__main__":
    unittest.main()
