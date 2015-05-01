from src.demo import greet, calculate_total


def test_greet():
    assert greet("Git") == "Hello, Git!"


def test_calculate_total():
    assert calculate_total([1, 2, 3]) == 6
