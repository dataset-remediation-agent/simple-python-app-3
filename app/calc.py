"""A tiny arithmetic expression evaluator."""


def evaluate(expression):
    """Evaluate an arithmetic expression string and return the result."""
    # CWE-94: Code Injection — eval() runs any Python the caller supplies,
    # not just arithmetic.
    return eval(expression)
