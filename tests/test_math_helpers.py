import pytest
from utils import math_helpers

def test_add():
    assert math_helpers.add(2, 3) == 5
    assert math_helpers.add(-1, 1) == 0

def test_multiply():
    assert math_helpers.multiply(2, 3) == 6
    assert math_helpers.multiply(-1, 1) == -1
