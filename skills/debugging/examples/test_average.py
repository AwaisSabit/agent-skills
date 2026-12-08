import pytest

from average import average


def test_average_of_numbers():
    assert average([2, 4, 6]) == 4


def test_average_of_empty_list_raises_value_error():
    with pytest.raises(ValueError, match="empty"):
        average([])
