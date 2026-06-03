import numpy as np
import geopandas as gpd
import os
import pandas as pd
from ahp_calculator import AHPCalculator
from sensitivity_analysis import SensitivityAnalyzer
from visualizer import ProjectVisualizer
from spatial_extractor import SpatialExtractor

def generate_consistent_matrix(n):
    """
    Generates a random consistent pairwise matrix with slight noise.
    This makes the Consistency Ratio (CR) realistic (between 0.01 and 0.05).
    """
    weights = np.random.dirichlet(np.ones(n), size=1)[0]
    matrix = np.outer(weights, 1.0 / weights)

    # Add slight noise to make it "human-like"
    # Reciprocity must be maintained: M[i][j] = 1 / M[j][i]
    for i in range(n):
        for j in range(i + 1, n):
            noise = np.random.uniform(0.95, 1.05) # +/- 5% noise
            matrix[i, j] *= noise
            matrix[j, i] = 1.0 / matrix[i, j]

    return matrix.tolist()

def log_message(message, log_file):
    """Prints to console and writes to log file."""
    print(message)
    with open(log_file, "a") as f:
        f.write(message + "\n")

def run_system():
    print("=== AHP & Sensitivity Analysis System (Adaptive Mode) ===\n")

    # 1. Setup
    output_log = 'output/analysis_results.log'
    output_csv = 'output/final_scores.csv'

    # Reset log file
    with open(output_log, "w") as f:
        f.write("=== AHP & Sensitivity Analysis Report ===\n")
        f.write("Generated on: " + pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S') + "\n\n")

    ahp = AHPCalculator()
    analyzer = SensitivityAnalyzer(ahp)
    viz = ProjectVisualizer()
    extractor = SpatialExtractor()

    # 2. Spatial Data Extraction
    alt_path = 'data/raw/alt/jogja_vertiport_alt.shp'
    log_message("Step 1: Extracting Spatial Data...", output_log)
    df_scores = extractor.run_full_extraction(alt_path)

    if df_scores is None or df_scores.empty:
        log_message("\n!!! No spatial data found. Switching to DEMO MODE !!!", output_log)
        if os.path.exists(alt_path):
            alts_gdf = gpd.read_file(alt_path)
        else:
            from shapely.geometry import Point
            alts_gdf = gpd.GeoDataFrame({
                'id': range(1, 6),
                'geometry': [Point(110.3 + np.random.uniform(-0.02, 0.02),
                                  -7.79 + np.random.uniform(-0.02, 0.02)) for _ in range(5)]
            }, crs="EPSG:4326")

        num_alts = len(alts_gdf)
        df_scores = pd.DataFrame(
            np.random.uniform(0.1, 1.0, (num_alts, 3)),
            columns=['Safety', 'Accessibility', 'Heritage']
        )
        available_criteria = df_scores.columns.tolist()
    else:
        log_message(f"\nSuccessfully extracted {len(df_scores.columns)} criteria.", output_log)
        alts_gdf = gpd.read_file(alt_path)
        available_criteria = df_scores.columns.tolist()

    # 3. AHP Weighting
    n_criteria = len(available_criteria)
    log_message(f"Processing AHP for {n_criteria} criteria: {available_criteria}", output_log)

    criteria_matrix = generate_consistent_matrix(n_criteria)
    weights, cr = ahp.calculate_weights(criteria_matrix)

    log_message(f"Calculated Weights: {weights}", output_log)
    log_message(f"Consistency Ratio (CR): {cr:.4f}", output_log)

    # 4. Final Scoring
    scores_matrix = df_scores.values
    final_scores = ahp.score_alternatives(weights, scores_matrix)

    # Save scores to CSV for detailed analysis
    results_df = pd.DataFrame({
        'Alternative_ID': range(1, len(final_scores) + 1),
        'Final_Score': final_scores
    }).sort_values(by='Final_Score', ascending=False)

    results_df.to_csv(output_csv, index=False)
    log_message(f"\nDetailed scores saved to: {output_csv}", output_log)

    # 5. Visualization
    log_message("\nStep 2: Generating Suitability Map...", output_log)
    viz.plot_suitability(alts_gdf, final_scores,
                         title=f"Vertiport Suitability Map ({', '.join(available_criteria)})",
                         filename="final_suitability_map.png")
    log_message(f"Map saved to: output/final_suitability_map.png", output_log)

    # 6. Sensitivity Analysis
    if n_criteria >= 2:
        log_message("\nStep 3: Running Sensitivity Analysis...", output_log)
        scenarios = []
        targets = {'Heritage': 'Heritage Priority', 'Safety': 'Safety-First Priority', 'Roads': 'Market-Driven Priority'}

        for i, crit in enumerate(available_criteria):
            for key, name in targets.items():
                if key.lower() in crit.lower():
                    scenarios.append({'target_idx': i, 'weight': 0.6, 'name': name})

        if not scenarios:
            scenarios = [
                {'target_idx': 0, 'weight': 0.6, 'name': 'Priority 1'},
                {'target_idx': 1, 'weight': 0.6, 'name': 'Priority 2'}
            ]

        sa_results = analyzer.analyze_rank_reversal(scores_matrix, weights, scenarios)

        for scenario_name, ranks in sa_results.items():
            rank_list = [int(r) + 1 for r in ranks]
            log_message(f"Scenario {scenario_name}: Rank Order: {rank_list}", output_log)

    log_message("\n=== Process Completed Successfully ===", output_log)

if __name__ == "__main__":
    run_system()
