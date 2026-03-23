import pytest

from utils import calculate_average_score


@pytest.fixture
def sample_marks():
    return [80, 90, 100]


def test_calculate_average_score(sample_marks):
    result = calculate_average_score(sample_marks)

    assert result == 90


def test_calculate_average_score_empty_list():
    result = calculate_average_score([])

    assert result == 0
