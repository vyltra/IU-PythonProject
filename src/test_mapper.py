import math

import pandas as pd

from models import TestResult


class DataPointMapper:
    """Maps test data points to selected ideal functions."""

    def __init__(self, engine):
        self.engine = engine

    def load_data(self) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
        """Load test data, ideal functions, and selected functions."""
        test_df = pd.read_sql_table("test_data", self.engine)
        ideal_df = pd.read_sql_table("ideal_functions", self.engine)
        selected_df = pd.read_sql_table("selected_ideal_functions", self.engine)

        return test_df, ideal_df, selected_df

    @staticmethod
    def calculate_delta(test_y: float, ideal_y: float) -> float:
        """Calculate absolute y deviation between test point and ideal function."""
        return abs(test_y - ideal_y)

    @staticmethod
    def calculate_threshold(max_deviation: float) -> float:
        """Calculate allowed deviation threshold."""
        return max_deviation * math.sqrt(2)

    def map_test_points(self) -> list[dict]:
        """Map every test point to the closest valid selected ideal function."""
        test_df, ideal_df, selected_df = self.load_data()

        results = []

        for _, test_row in test_df.iterrows():
            test_x = test_row["x"]
            test_y = test_row["y"]

            ideal_row = ideal_df[ideal_df["x"] == test_x]

            if ideal_row.empty:
                results.append(
                    {
                        "x": float(test_x),
                        "y": float(test_y),
                        "delta_y": None,
                        "ideal_function_no": None,
                    }
                )
                continue

            ideal_row = ideal_row.iloc[0]

            best_assignment = None

            for _, selected_row in selected_df.iterrows():
                ideal_function = selected_row["ideal_function"]
                max_deviation = selected_row["max_deviation"]

                ideal_y = ideal_row[ideal_function]
                delta_y = self.calculate_delta(test_y, ideal_y)
                threshold = self.calculate_threshold(max_deviation)

                if delta_y <= threshold:
                    if best_assignment is None or delta_y < best_assignment["delta_y"]:
                        best_assignment = {
                            "x": float(test_x),
                            "y": float(test_y),
                            "delta_y": float(delta_y),
                            "ideal_function_no": int(ideal_function.replace("y", "")),
                        }

            if best_assignment is not None:
                results.append(best_assignment)
            else:
                results.append(
                    {
                        "x": float(test_x),
                        "y": float(test_y),
                        "delta_y": None,
                        "ideal_function_no": None,
                    }
                )

        return results

    def store_results(self, session, results: list[dict]) -> None:
        """Store mapped test point results in the database."""
        objects = [TestResult(**result) for result in results]

        session.add_all(objects)
        session.commit()