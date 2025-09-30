def calculator(expr: str) -> str:
    # VERY small safe expression evaluator for +-*x/ and parentheses
    allowed = "0123456789+-*/(). x"
    if any(ch not in allowed for ch in expr):
        return "unsupported expression"
    expr = expr.replace("x", "*")
    try:
        return str(eval(expr, {"__builtins__": {}}, {}))
    except Exception as e:
        return f"error: {e}"
