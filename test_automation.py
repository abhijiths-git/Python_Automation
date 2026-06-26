# Test 1: A simple logical pass
def test_math_addition():
    assert 2 + 2 == 4

# Test 2: Simulating what happens when data matches expectations
def test_data_comparison():
    expected_ids = {101, 102, 103}
    actual_ids = {101, 102, 103}
    assert expected_ids == actual_ids