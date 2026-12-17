import pytest
from batch_calculator import process_calculation
from calculator import add, subtract, multiply, divide


# --- Failing test retained for evidence (R5) ---
def test_add_with_whitespace_and_decimals():
    status, result, error = process_calculation("add", " 12.5 ", " 7.5 ")
    assert status == "OK"
    assert result == pytest.approx(20.0)
    assert error == ""


# --- Comprehensive tests (R1, R2, R3) ---
def test_subtract_negative():
    status, result, error = process_calculation("subtract", "-3.5", "2.25")
    assert status == "OK"
    assert result == pytest.approx(-5.75)
    assert error == ""


def test_multiply_zero():
    status, result, error = process_calculation("multiply", "0", "99.9")
    assert status == "OK"
    assert result == pytest.approx(0.0)
    assert error == ""


def test_divide_decimal():
    status, result, error = process_calculation("divide", " 8.4 ", " 2.1 ")
    assert status == "OK"
    assert result == pytest.approx(4.0)
    assert error == ""


def test_unknown_operation():
    status, result, error = process_calculation("power", "2", "3")
    assert status == "ERROR"
    assert result == ""
    assert error == "UNKNOWN_OPERATION"


def test_unknown_operation_case_sensitive():
    status, result, error = process_calculation("Add", "2", "3")
    assert status == "ERROR"
    assert result == ""
    assert error == "UNKNOWN_OPERATION"


def test_invalid_number_empty():
    status, result, error = process_calculation("add", "", "3")
    assert status == "ERROR"
    assert result == ""
    assert error == "INVALID_NUMBER"


def test_invalid_number_non_numeric():
    status, result, error = process_calculation("multiply", "hello", "2")
    assert status == "ERROR"
    assert result == ""
    assert error == "INVALID_NUMBER"


def test_division_by_zero():
    status, result, error = process_calculation("divide", "9", "0")
    assert status == "ERROR"
    assert result == ""
    assert error == "DIVISION_BY_ZERO"


def test_error_priority_unknown_before_invalid():
    status, result, error = process_calculation("power", "hello", "world")
    assert status == "ERROR"
    assert result == ""
    assert error == "UNKNOWN_OPERATION"


def test_error_priority_invalid_before_division_zero():
    status, result, error = process_calculation("divide", "hello", "0")
    assert status == "ERROR"
    assert result == ""
    assert error == "INVALID_NUMBER"


# --- Regression tests for lab calculator (R3) ---
def test_lab_add():
    assert add(1, 2) == 3


def test_lab_subtract():
    assert subtract(10, 4) == 6


def test_lab_multiply():
    assert multiply(3, -2) == -6


def test_lab_divide():
    assert divide(7, 2) == 3.5