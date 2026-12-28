"""Business-logic tests for the arithmetic evaluator.

They assert correct arithmetic results, which a safe expression parser must
also produce.
"""

from app.calc import evaluate


def test_evaluate_respects_precedence():
    assert evaluate("2 + 3 * 4") == 14


def test_evaluate_parentheses():
    assert evaluate("(10 - 2) / 4") == 2.0


def test_evaluate_single_number():
    assert evaluate("42") == 42
