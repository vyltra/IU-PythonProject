from pathlib import Path

import pandas as pd
from bokeh.io import output_file, save
from bokeh.models import TabPanel, Tabs
from bokeh.plotting import figure
from bokeh.palettes import Category10
from sqlalchemy.engine import Engine


class DataVisualizer:
    """Creates Bokeh visualizations from database tables."""

    def __init__(self, engine: Engine, output_path: str | Path):
        self.engine = engine
        self.output_path = Path(output_path)

    def load_table(self, table_name: str) -> pd.DataFrame:
        """Load a database table into a DataFrame."""
        return pd.read_sql_table(table_name, self.engine)

    def create_training_plot(self):
        """Create plot for training data."""
        df = self.load_table("training_data")

        plot = figure(
            title="Training Data",
            x_axis_label="x",
            y_axis_label="y",
            width=1000,
            height=600,
        )

        for column in ["y1", "y2", "y3", "y4"]:
            plot.line(df["x"], df[column], legend_label=column, line_width=2)

        plot.legend.click_policy = "hide"
        return plot

    def create_ideal_functions_plot(self):
        """Create plot for all ideal functions."""
        df = self.load_table("ideal_functions")

        plot = figure(
            title="Ideal Functions",
            x_axis_label="x",
            y_axis_label="y",
            width=1000,
            height=600,
        )

        for i in range(1, 51):
            column = f"y{i}"
            plot.line(df["x"], df[column], legend_label=column, line_width=1)

        plot.legend.click_policy = "hide"
        return plot

    def create_test_data_plot(self):
        """Create scatter plot for raw test data."""
        df = self.load_table("test_data")

        plot = figure(
            title="Raw Test Data",
            x_axis_label="x",
            y_axis_label="y",
            width=1000,
            height=600,
        )

        plot.scatter(df["x"], df["y"], size=6, legend_label="test data")

        plot.legend.click_policy = "hide"
        return plot

    def create_selected_functions_plot(self):
        """Create plot comparing training functions with selected ideal functions."""
        training_df = self.load_table("training_data")
        ideal_df = self.load_table("ideal_functions")
        selected_df = self.load_table("selected_ideal_functions")

        color_palette = Category10[10]

        plot = figure(
            title="Training Functions vs Selected Ideal Functions",
            x_axis_label="x",
            y_axis_label="y",
            width=1000,
            height=600,
        )

        for index, (_, row) in enumerate(selected_df.iterrows()):
            training_column = row["training_function"]
            ideal_column = row["ideal_function"]

            color = color_palette[index]

            plot.line(
                training_df["x"],
                training_df[training_column],
                legend_label=f"training {training_column}",
                line_width=3,
                color=color,
            )

            plot.line(
                ideal_df["x"],
                ideal_df[ideal_column],
                legend_label=f"ideal {ideal_column}",
                line_width=2,
                line_dash="dashed",
                color=color,
            )

        plot.legend.click_policy = "hide"
        return plot

    def create_mapped_test_points_plot(self):
        """Create scatter plot for mapped and unmapped test results."""
        ideal_df = self.load_table("ideal_functions")
        selected_df = self.load_table("selected_ideal_functions")
        results_df = self.load_table("test_results")

        color_palette = Category10[10]

        selected_functions = selected_df["ideal_function"].tolist()
        color_map = {
            ideal_function: color_palette[index]
            for index, ideal_function in enumerate(selected_functions)
        }

        plot = figure(
            title="Mapped Test Points with Selected Ideal Functions",
            x_axis_label="x",
            y_axis_label="y",
            width=1000,
            height=600,
        )

        for ideal_function in selected_functions:
            plot.line(
                ideal_df["x"],
                ideal_df[ideal_function],
                legend_label=f"ideal {ideal_function}",
                line_width=2,
                color=color_map[ideal_function],
            )

        mapped_df = results_df[results_df["ideal_function_no"].notna()]
        unmapped_df = results_df[results_df["ideal_function_no"].isna()]

        for ideal_function in selected_functions:
            function_no = int(ideal_function.replace("y", ""))
            points = mapped_df[mapped_df["ideal_function_no"] == function_no]

            if points.empty:
                continue

            plot.scatter(
                points["x"],
                points["y"],
                size=7,
                color=color_map[ideal_function],
                legend_label=f"mapped to {ideal_function}",
            )

        if not unmapped_df.empty:
            plot.scatter(
                unmapped_df["x"],
                unmapped_df["y"],
                size=7,
                marker="x",
                color="black",
                legend_label="unmapped",
            )

        plot.legend.click_policy = "hide"
        return plot

    def create_dashboard(self) -> None:
        """Create and save a Bokeh dashboard as an HTML file."""
        self.output_path.parent.mkdir(parents=True, exist_ok=True)

        output_file(self.output_path)

        tabs = Tabs(
            tabs=[
                TabPanel(child=self.create_training_plot(), title="Training Data"),
                TabPanel(child=self.create_ideal_functions_plot(), title="Ideal Functions"),
                TabPanel(child=self.create_test_data_plot(), title="Raw Test Data"),
                TabPanel(
                    child=self.create_selected_functions_plot(),
                    title="Selected Functions",
                ),
                TabPanel(
                    child=self.create_mapped_test_points_plot(),
                    title="Mapped Test Points",
                ),
            ]
        )

        save(tabs)