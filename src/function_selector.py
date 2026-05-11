import pandas as pd

from models import SelectedIdealFunction


class IdealFunctionSelector:
    """Selects the best matching ideal functions for the training data."""

    def __init__(self, engine):
        self.engine = engine

    def load_data(self) -> tuple[pd.DataFrame, pd.DataFrame]:
        """Load training and ideal function data from the database."""
        training_df = pd.read_sql_table("training_data", self.engine)
        ideal_df = pd.read_sql_table("ideal_functions", self.engine)

        return training_df, ideal_df

    @staticmethod
    def calculate_least_squares(
        merged_df: pd.DataFrame,
        training_column: str,
        ideal_column: str,
    ) -> float:
        """Calculate least squares error between one training and one ideal function."""
        return ((merged_df[training_column] - merged_df[ideal_column]) ** 2).sum()

    @staticmethod
    def calculate_max_deviation(
        merged_df: pd.DataFrame,
        training_column: str,
        ideal_column: str,
    ) -> float:
        """Calculate maximum absolute deviation between training and ideal function."""
        return (merged_df[training_column] - merged_df[ideal_column]).abs().max()

    def find_best_matches(self) -> list[dict]:
        """Find the best ideal function for each training function."""
        training_df, ideal_df = self.load_data()

        results = []

        training_columns = ["y1", "y2", "y3", "y4"]
        ideal_columns = [f"y{i}" for i in range(1, 51)]

        for training_column in training_columns:
            best_match = None

            training_values = training_df[["x", training_column]].rename(
                columns={training_column: "training_y"}
            )

            for ideal_column in ideal_columns:
                ideal_values = ideal_df[["x", ideal_column]].rename(
                    columns={ideal_column: "ideal_y"}
                )

                merged_df = training_values.merge(
                    ideal_values,
                    on="x",
                    how="inner",
                )

                error = self.calculate_least_squares(
                    merged_df,
                    "training_y",
                    "ideal_y",
                )

                max_deviation = self.calculate_max_deviation(
                    merged_df,
                    "training_y",
                    "ideal_y",
                )

                if best_match is None or error < best_match["least_squares_error"]:
                    best_match = {
                        "training_function": training_column,
                        "ideal_function": ideal_column,
                        "least_squares_error": float(error),
                        "max_deviation": float(max_deviation),
                    }

            results.append(best_match)

        return results

    def store_best_matches(self, session, matches: list[dict]) -> None:
        """Store selected ideal functions in the database."""
        objects = [SelectedIdealFunction(**match) for match in matches]

        session.add_all(objects)
        session.commit()