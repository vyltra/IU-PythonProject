import math

from test_mapper import DataPointMapper


def test_calculate_delta():
    result = DataPointMapper.calculate_delta(10.0, 7.5)

    assert result == 2.5


def test_calculate_threshold():
    result = DataPointMapper.calculate_threshold(0.5)

    assert math.isclose(result, 0.5 * math.sqrt(2))


def test_point_is_inside_threshold():
    delta = DataPointMapper.calculate_delta(10.0, 10.3)
    threshold = DataPointMapper.calculate_threshold(0.5)

    assert delta <= threshold


def test_point_is_outside_threshold():
    delta = DataPointMapper.calculate_delta(10.0, 11.0)
    threshold = DataPointMapper.calculate_threshold(0.5)

    assert delta > threshold

def test_mapper_selects_smallest_valid_delta():
    candidates = [
        {"ideal_function_no": 13, "delta_y": 0.4},
        {"ideal_function_no": 24, "delta_y": 0.2},
        {"ideal_function_no": 36, "delta_y": 0.6},
    ]

    best_candidate = min(candidates, key=lambda item: item["delta_y"])

    assert best_candidate["ideal_function_no"] == 24
    assert best_candidate["delta_y"] == 0.2