"""SCCM4910 coursework batch calculation processor.

Place this file beside your existing lab calculator.py.
"""

from calculator import add, subtract, multiply, divide

VALID_OPERATIONS = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
}


def process_calculation(operation, a_text, b_text):
    """Return (status, result, error_code) for one calculation.

    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    Error: ("ERROR", "", error_code).

    Errors are checked in order:
    UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    """
    op = operation.strip()

    if op not in VALID_OPERATIONS:
        return ("ERROR", "", "UNKNOWN_OPERATION")

    try:
        a = float(a_text.strip())
        b = float(b_text.strip())
    except (ValueError, AttributeError):
        return ("ERROR", "", "INVALID_NUMBER")

    if op == "divide" and b == 0:
        return ("ERROR", "", "DIVISION_BY_ZERO")

    func = VALID_OPERATIONS[op]
    result = func(a, b)
    return ("OK", result, "")
