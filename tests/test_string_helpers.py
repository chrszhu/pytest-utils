import pytest
from utils import string_helpers

def test_to_uppercase():
    assert string_helpers.to_uppercase('abc') == 'ABC'
    assert string_helpers.to_uppercase('AbC') == 'ABC'

def test_reverse_string():
    assert string_helpers.reverse_string('abc') == 'cba'
    assert string_helpers.reverse_string('') == ''
