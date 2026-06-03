import geopandas as gpd
import pandas as pd
import rasterio
import numpy as np
import os

class SpatialExtractor:
    """
    Handles extraction of spatial values from various layers to
    the candidate alternatives points.
    """

    def __init__(self, raw_data_path='data/raw'):
        self.raw_path = raw_data_path

    def extract_raster_value(self, point_gdf, raster_path):
        """
        Samples values from a raster file (.tif) at the locations of points.
        """
        values = []
        with rasterio.open(raster_path) as src:
            coords = [(x, y) for x, y in zip(point_gdf.geometry.x, point_gdf.geometry.y)]
            sampled_gen = src.sample(coords)
            values = [val[0] for val in sampled_gen]
        return np.array(values)

    def extract_vector_distance(self, point_gdf, vector_path):
        """
        Calculates the minimum distance from each point to the nearest feature in a vector file.
        """
        target_gdf = gpd.read_file(vector_path)
        # Ensure both use the same CRS (Coordinate Reference System)
        target_gdf = target_gdf.to_crs(point_gdf.crs)

        distances = []
        for geom in point_gdf.geometry:
            # Find distance to the nearest geometry in target_gdf
            min_dist = target_gdf.geometry.distance(geom).min()
            distances.append(min_dist)

        return np.array(distances)

    def normalize_values(self, values, reverse=False):
        """
        Normalizes values to a 0-1 scale.
        :param reverse: If True, higher original value gets lower normalized score (e.g. for distance/slope).
        """
        v_min = np.min(values)
        v_max = np.max(values)

        if v_max == v_min:
            return np.ones_like(values)

        norm = (values - v_min) / (v_max - v_min)

        if reverse:
            norm = 1.0 - norm

        return norm

    def _get_first_file(self, folder, extension):
        """Helper to find the first file with a given extension in a folder."""
        full_folder = os.path.join(self.raw_path, folder)
        if not os.path.exists(full_folder):
            return None
        files = [f for f in os.listdir(full_folder) if f.endswith(extension)]
        return os.path.join(full_folder, files[0]) if files else None

    def _get_all_files(self, folder, extension):
        """Helper to find all files with a given extension in a folder."""
        full_folder = os.path.join(self.raw_path, folder)
        if not os.path.exists(full_folder):
            return []
        return [os.path.join(full_folder, f) for f in os.listdir(full_folder) if f.endswith(extension)]

    def run_full_extraction(self, alt_path):
        """
        Main pipeline to extract all criteria for the alternatives.
        Adaptive filename detection: finds any valid .shp or .tif in the target folders.
        """
        if not os.path.exists(alt_path):
            print(f"Error: Alternatives file {alt_path} not found. Cannot proceed.")
            return None

        alts = gpd.read_file(alt_path)
        extracted_data = {}

        # Mapping: Criterion Name -> (Folder, Extension, is_raster, reverse_norm, is_multi_file)
        criteria_map = {
            'slope': ('slope_demnas', '.tif', True, True, False),
            'roads': ('roads', '.shp', False, True, False),
            'hazard': ('hazard', '.shp', False, True, False),
            'poi': ('poi', '.shp', False, True, True), # Multi-file
            'heritage': ('heritage', '.shp', False, True, False),
            'zoning': ('zoning', '.shp', False, False, False),
            'density': ('building_footprint', '.shp', False, True, False),
        }

        available_criteria = []

        for crit, (folder, ext, is_raster, rev, is_multi) in criteria_map.items():
            if is_multi:
                # Logic for POI (multiple files)
                files = self._get_all_files(folder, ext)
                if files:
                    print(f"Processing {crit} using {len(files)} files in {folder}...")
                    try:
                        # Merge all SHPs in the folder
                        combined_gdf = pd.concat([gpd.read_file(f) for f in files], ignore_index=True)
                        combined_gdf = gpd.GeoDataFrame(combined_gdf, crs=alts.crs)

                        # We use the distance logic from extract_vector_distance but inline
                        distances = []
                        for geom in alts.geometry:
                            min_dist = combined_gdf.geometry.distance(geom).min()
                            distances.append(min_dist)

                        extracted_data[crit] = self.normalize_values(np.array(distances), reverse=rev)
                        available_criteria.append(crit)
                    except Exception as e:
                        print(f"Error processing multi-file {crit}: {e}. Skipping.")
                else:
                    print(f"No files found for {crit} in {folder}. Skipping.")
            else:
                # Logic for single file
                file_path = self._get_first_file(folder, ext)
                if file_path:
                    print(f"Processing {crit} using {file_path}...")
                    try:
                        if is_raster:
                            vals = self.extract_raster_value(alts, file_path)
                        else:
                            vals = self.extract_vector_distance(alts, file_path)

                        extracted_data[crit] = self.normalize_values(vals, reverse=rev)
                        available_criteria.append(crit)
                    except Exception as e:
                        print(f"Error processing {crit}: {e}. Skipping.")
                else:
                    print(f"No valid {ext} file found for {crit} in {folder}. Skipping.")

        if not extracted_data:
            print("No spatial data found. Returning empty DataFrame.")
            return pd.DataFrame()

        return pd.DataFrame(extracted_data)
