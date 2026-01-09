import pytest
from app.services.random_service import generate_between

def test_generate_between_success():
    result = generate_between(10,20)
    assert 10 <= result <= 20

def test_generate_between_invalid_range():
    with pytest.raises(ValueError):
        generate_between(20,10)