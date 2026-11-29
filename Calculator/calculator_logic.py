# Handles the calculator's mathematical expressions.
# Keeping this separate allows automated unit testing.
def calculate(expression):
    return str(eval(expression, {"__builtins__": {}}, {}))


# # Deliberate defect for CI testing
# def calculate(expression):
#     return str(eval(expression.replace("+", "-"), {"__builtins__": {}}, {}))

