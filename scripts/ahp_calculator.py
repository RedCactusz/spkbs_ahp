import numpy as np

class AHPCalculator:
    """
    Handles Analytical Hierarchy Process (AHP) calculations including:
    - Eigenvector method for weights
    - Consistency Ratio (CR) check
    - Final scoring for alternatives
    """

    def __init__(self):
        # Standard Random Index (RI) for matrices of size 1 to 10
        # Source: Saaty's RI table
        self.ri_table = {
            1: 0.00, 2: 0.00, 3: 0.16, 4: 0.90, 5: 1.12,
            6: 1.24, 7: 1.32, 8: 1.41, 9: 1.45, 10: 1.49
        }

    def calculate_weights(self, matrix):
        """
        Calculates weights from a pairwise comparison matrix.
        Returns: (weights, consistency_ratio)
        """
        matrix = np.array(matrix, dtype=float)
        n = matrix.shape[0]

        # 1. Calculate the principle eigenvector (Weights)
        # Simple approach: Normalizing by column and taking average of rows
        col_sums = matrix.sum(axis=0)
        norm_matrix = matrix / col_sums
        weights = norm_matrix.mean(axis=1)

        # Normalize weights to sum to 1
        weights = weights / weights.sum()

        # 2. Calculate Consistency Ratio (CR)
        # Consistent matrix = Weight vector * Weight vector transpose
        ideal_matrix = np.outer(weights, 1.0 / weights)

        # Calculate Consistency Index (CI)
        # CI = (lambda_max - n) / (n - 1)
        # lambda_max = sum( (matrix * weight) / weight ) / n
        weighted_sum = np.dot(matrix, weights)
        lambda_max = np.mean(weighted_sum / weights)

        ci = (lambda_max - n) / (n - 1) if n > 1 else 0
        ri = self.ri_table.get(n, 1.49)

        cr = ci / ri if ri > 0 else 0

        return weights, cr

    def score_alternatives(self, criteria_weights, alternatives_matrix):
        """
        Combines weights and alternative scores to get final rankings.

        :param criteria_weights: Array of weights for each criterion.
        :param alternatives_matrix: Matrix where rows=alternatives, cols=criteria values (normalized).
        :return: Array of final scores for each alternative.
        """
        alternatives_matrix = np.array(alternatives_matrix, dtype=float)
        criteria_weights = np.array(criteria_weights, dtype=float)

        # Final Score = Sum of (Weight_i * Score_i)
        final_scores = np.dot(alternatives_matrix, criteria_weights)

        return final_scores
