from calculator import add, subtract, multiply, divide;
import pytest;

def test_add():
    assert add(10, 5) == 15;

def test_add_negative_numbers():
    assert add(-2, -3) == -5;

def test_subtract():
    assert subtract(10, 5) == 5;

def test_multiply():
    assert multiply(10, 5) == 50;

def test_divide():
    assert divide(10, 5) == 2;

def test_divide_by_zero():

    with pytest.raises(ValueError):
        divide(10, 0);

def test_multiply_by_zero():
    assert multiply(10, 0) == 0;

def test_divide_decimal_result():
    assert divide(5, 2) == 2.5;