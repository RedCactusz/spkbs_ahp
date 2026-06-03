import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
import os

class ProjectVisualizer:
    """
    Handles spatial visualization of AHP results.
    Plots the candidate points over the city boundary with a color scale.
    """

    def __init__(self, boundary_path='data/raw/city_boundary/adm_kotaJogja.shp', output_dir='output'):
        self.boundary_path = boundary_path
        self.output_dir = output_dir

        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def plot_suitability(self, alt_gdf, scores, title="Vertiport Suitability Map", filename="suitability_map.png"):
        """
        Creates a map where point colors represent the AHP suitability score.

        :param alt_gdf: GeoDataFrame of candidate points.
        :param scores: Array of final scores for each point.
        :param title: Map title.
        :param filename: Resulting image filename.
        """
        # 1. Load Boundary
        try:
            boundary = gpd.read_file(self.boundary_path)
        except Exception as e:
            print(f"Error loading boundary: {e}. Using mock boundary.")
            # Create a simple bounding box if boundary file is missing
            boundary = alt_gdf.unary_union
            # This is just a fallback; ideally the .shp is used

        # Ensure CRS matches
        if boundary.crs != alt_gdf.crs:
            boundary = boundary.to_crs(alt_gdf.crs)

        fig, ax = plt.subplots(figsize=(10, 10))

        # Plot City Boundary
        boundary.plot(ax=ax, color='#e0e0e0', edgecolor='#333333', linewidth=1, label='Kota Yogyakarta')

        # Plot Alternatives with color scale (RdYlGn = Red Yellow Green)
        scatter = alt_gdf.plot(
            ax=ax,
            column=scores,
            cmap='RdYlGn',
            legend=True,
            markersize=50,
            edgecolor='black',
            linewidth=0.5,
            legend_kwds={'label': "Suitability Score", 'orientation': "horizontal", 'pad': 0.01}
        )

        ax.set_title(title, fontsize=15, pad=20)
        ax.set_axis_off()

        # Save output
        output_path = os.path.join(self.output_dir, filename)
        plt.savefig(output_path, bbox_inches='tight', dpi=300)
        plt.close()

        print(f"Map saved successfully to: {output_path}")
        return output_path
