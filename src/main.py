from pathlib import Path

from sqlalchemy.exc import SQLAlchemyError

from data_loader import ValidatedCSVLoader
from database import Database
from exceptions import DatabaseError
from models import IdealFunction, TestData, TrainingData, SelectedIdealFunction
from visualizer import DataVisualizer
from function_selector import IdealFunctionSelector
from test_mapper import DataPointMapper


def insert_dataframe(session, df, model_class) -> None:
    """Insert a pandas DataFrame into a database table using SQLAlchemy ORM."""
    records = df.to_dict(orient="records")

    objects = [model_class(**record) for record in records]

    session.add_all(objects)
    session.commit()


def main() -> None:
    """Load CSV datasets and store them in an SQLite database."""

    root_dir = Path(__file__).resolve().parent.parent
    dataset_dir = root_dir / "dataset"
    db_path = root_dir / "functions.db"

    train_columns = ["x", "y1", "y2", "y3", "y4"]
    ideal_columns = ["x"] + [f"y{i}" for i in range(1, 51)]
    test_columns = ["x", "y"]

    train_df = ValidatedCSVLoader(
        dataset_dir / "train.csv",
        train_columns,
    ).load()

    ideal_df = ValidatedCSVLoader(
        dataset_dir / "ideal.csv",
        ideal_columns,
    ).load()

    test_df = ValidatedCSVLoader(
        dataset_dir / "test.csv",
        test_columns,
    ).load()

    print("Datasets successfully loaded into Memory.")

    database = Database(db_path)
    database.create_tables()

    session = database.get_session()

    try:
        # insert data into dataframe
        insert_dataframe(session, train_df, TrainingData)
        insert_dataframe(session, ideal_df, IdealFunction)
        insert_dataframe(session, test_df, TestData)

        print("Datasets successfully loaded into SQLite.")
        print(f"Database created at: {db_path}")

        # select ideal functions
        selector = IdealFunctionSelector(database.engine)
        matches = selector.find_best_matches()
        selector.store_best_matches(session, matches)

        print("Selected ideal functions:")
        for match in matches:
            print(
                f"{match['training_function']} -> {match['ideal_function']} "
                f"(error={match['least_squares_error']:.4f}, "
                f"max_deviation={match['max_deviation']:.4f})"
            )

        # map test data to ideal functions
        mapper = DataPointMapper(database.engine)
        test_results = mapper.map_test_points()
        mapper.store_results(session, test_results)
        mapped_count = sum(
            1 for result in test_results if result["ideal_function_no"] is not None
        )
        print(f"Mapped test points: {mapped_count}/{len(test_results)}")

        # visualize data
        visualizer = DataVisualizer(
        database.engine,
        root_dir / "output" / "dataset_visualization.html",
        )

        visualizer.create_dashboard()
        print("Visualization created at: output/dataset_visualization.html")

        

    except SQLAlchemyError as exc:
        session.rollback()
        raise DatabaseError("Could not insert dataset rows.") from exc

    finally:
        session.close()

    


if __name__ == "__main__":
    main()