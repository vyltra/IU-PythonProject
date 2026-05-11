import pandas as pd

from function_selector import IdealFunctionSelector


def test_calculate_least_squares():
    df = pd.DataFrame(
        {
            "training_y": [1.0, 2.0, 3.0],
            "ideal_y": [1.0, 2.5, 5.0],
        }
    )

    result = IdealFunctionSelector.calculate_least_squares(
        df,
        "training_y",
        "ideal_y",
    )

    assert result == 4.25


def test_calculate_max_deviation():
    df = pd.DataFrame(
        {
            "training_y": [1.0, 2.0, 3.0],
            "ideal_y": [1.0, 2.5, 5.0],
        }
    )

    result = IdealFunctionSelector.calculate_max_deviation(
        df,
        "training_y",
        "ideal_y",
    )

    assert result == 2.0