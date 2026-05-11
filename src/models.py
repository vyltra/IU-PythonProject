from sqlalchemy import Column, Float, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class TrainingData(Base):
    """Represents the training dataset."""

    __tablename__ = "training_data"

    id = Column(Integer, primary_key=True, autoincrement=True)
    x = Column(Float, nullable=False)

    y1 = Column(Float, nullable=False)
    y2 = Column(Float, nullable=False)
    y3 = Column(Float, nullable=False)
    y4 = Column(Float, nullable=False)


class IdealFunction(Base):
    """Represents the ideal functions dataset."""

    __tablename__ = "ideal_functions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    x = Column(Float, nullable=False)

    for i in range(1, 51):
        locals()[f"y{i}"] = Column(Float, nullable=False)


class TestData(Base):
    """Represents the raw test dataset."""

    __tablename__ = "test_data"

    id = Column(Integer, primary_key=True, autoincrement=True)
    x = Column(Float, nullable=False)
    y = Column(Float, nullable=False)


class TestResult(Base):
    """Represents mapped test data results."""

    __tablename__ = "test_results"

    id = Column(Integer, primary_key=True, autoincrement=True)
    x = Column(Float, nullable=False)
    y = Column(Float, nullable=False)

    delta_y = Column(Float, nullable=True)
    ideal_function_no = Column(Integer, nullable=True)

class SelectedIdealFunction(Base):
    """Stores the best matching ideal function for each training function."""

    __tablename__ = "selected_ideal_functions"

    id = Column(Integer, primary_key=True, autoincrement=True)

    training_function = Column(String, nullable=False)
    ideal_function = Column(String, nullable=False)
    least_squares_error = Column(Float, nullable=False)
    max_deviation = Column(Float, nullable=False)