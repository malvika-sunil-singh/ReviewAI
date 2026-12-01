def calculate(a: float, b: float, operation: str):
    """Perform add, subtract, multiply or divide."""
    if operation=="add": return a+b
    if operation=="subtract": return a-b
    if operation=="multiply": return a*b
    if operation=="divide": return a/b
    raise ValueError("Unknown operation")
