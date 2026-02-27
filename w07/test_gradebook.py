import unittest
import numpy as np
from gradebook import get_letter_grade, calculate_weighted_score

class TestGradebookFunctions(unittest.TestCase):
    """
    Test suite for the core grading logic functions in gradebook.py.
    """

    def test_get_letter_grade(self):
        """
        Tests the get_letter_grade function across different score boundaries.
        (Criterion: Test function with >= 2 calls and >= 2 asserts)
        """
        self.assertEqual(get_letter_grade(93.0), 'A', "Score 93.0 should be 'A'")
        self.assertEqual(get_letter_grade(59.9), 'F', "Score 59.9 should be 'F'")

    def test_calculate_weighted_score(self):
        """
        Tests the calculate_weighted_score function with known inputs and weights.
        Weights: HW: 0.20 (2 scores), Quiz: 0.30 (2 scores), Exam: 0.50 (2 scores)
        Score list order: [HW1, HW2, Quiz1, Quiz2, Exam1, Exam2]
        (Test function with >= 2 calls and >= 2 asserts)
        """
        scores_perfect = [100, 100, 100, 100, 100, 100]
        result_perfect = calculate_weighted_score(scores_perfect)
        
        self.assertAlmostEqual(result_perfect, 100.0, 2, "Perfect scores should result in 100.0")
        scores_mixed = [90, 80, 70, 60, 50, 40]
        result_mixed = calculate_weighted_score(scores_mixed)
       
        self.assertAlmostEqual(result_mixed, 59.0, 2, "Mixed scores calculation failed")

        #Check the letter grade corresponding to the mixed score
        self.assertEqual(get_letter_grade(result_mixed), 'F', "A 59.0 score should be an 'F'")

if __name__ == '__main__':
    unittest.main(argv=['first-arg-is-ignored'], exit=False)