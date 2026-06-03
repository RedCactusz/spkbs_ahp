import numpy as np

class SensitivityAnalyzer:
    """
    Handles Sensitivity Analysis (SA) for AHP results.
    Allows shifting weights of specific criteria and observing rank reversals.
    """

    def __init__(self, ahp_calc):
        self.ahp_calc = ahp_calc

    def apply_scenario(self, base_weights, target_criteria_idx, weight_increase):
        """
        Shifts weights towards a specific criterion.

        :param base_weights: Original weight array.
        :param target_criteria_idx: Index of the criterion to be prioritized.
        :param weight_increase: The desired target weight (e.g., 0.6 for 60%).
        :return: New weight array normalized to 1.
        """
        new_weights = np.array(base_weights, dtype=float)
        n = len(new_weights)

        current_target_weight = new_weights[target_criteria_idx]
        diff = weight_increase - current_target_weight

        # Distribute the difference across other criteria proportionally
        others_sum = np.sum(new_weights) - current_target_weight

        if others_sum > 0:
            # Decrease others to make room for the target increase
            scale_factor = (others_sum - diff) / others_sum
            for i in range(n):
                if i != target_criteria_idx:
                    new_weights[i] *= scale_factor

        new_weights[target_criteria_idx] = weight_increase

        # Final normalization to ensure sum is exactly 1.0
        return new_weights / np.sum(new_weights)

    def analyze_rank_reversal(self, alternatives_matrix, base_weights, scenarios):
        """
        Calculates rankings across different scenarios.

        :param alternatives_matrix: Normalized scores for alternatives.
        :param base_weights: Baseline weights.
        :param scenarios: List of dicts [{'target_idx': 0, 'weight': 0.6, 'name': 'Heritage Priority'}, ...]
        :return: Dict containing rankings for each scenario.
        """
        results = {}

        # Baseline result
        base_scores = self.ahp_calc.score_alternatives(base_weights, alternatives_matrix)
        results['Baseline'] = np.argsort(base_scores)[::-1] # Indices of alternatives from best to worst

        for scenario in scenarios:
            shifted_weights = self.apply_scenario(
                base_weights,
                scenario['target_idx'],
                scenario['weight']
            )

            scenario_scores = self.ahp_calc.score_alternatives(shifted_weights, alternatives_matrix)
            results[scenario['name']] = np.argsort(scenario_scores)[::-1]

        return results
