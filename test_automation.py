def test_math_addition():
    assert 2 + 2 == 4


def test_data_comparison():
    expected_ids = {101, 102, 103}
    actual_ids = {101, 102, 103}
    assert expected_ids == actual_ids