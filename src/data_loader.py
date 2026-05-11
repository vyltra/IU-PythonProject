from pathlib import Path

import pandas as pd

from exceptions import DatasetLoadError, DatasetValidationError


class BaseCSVLoader:
    """Base CSV loader."""

    def __init__(self, file_path: str | Path):
        self.file_path = Path(file_path)

    def load(self) -> pd.DataFrame:
        """Load CSV file into a pandas DataFrame."""
        if not self.file_path.exists():
            raise DatasetLoadError(f"File not found: {self.file_path}")

        try:
            return pd.read_csv(self.file_path)
        except Exception as exc:
            raise DatasetLoadError(f"Could not load CSV file: {self.file_path}") from exc


class ValidatedCSVLoader(BaseCSVLoader):
    """CSV loader with column validation."""

    def __init__(self, file_path: str | Path, expected_columns: list[str]):
        super().__init__(file_path)
        self.expected_columns = expected_columns

    def load(self) -> pd.DataFrame:
        """Load and validate CSV file."""
        df = super().load()

        missing_columns = set(self.expected_columns) - set(df.columns)
        if missing_columns:
            raise DatasetValidationError(
                f"{self.file_path.name} is missing columns: {missing_columns}"
            )

        return df