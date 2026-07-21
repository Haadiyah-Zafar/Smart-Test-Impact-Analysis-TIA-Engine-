def add(a, b):
    # DUMMY COMMENT: We added this line to test our Git Diff Parser!
    return a + b

def subtract(a, b):
    # DUMMY COMMENT: Another test change to trigger engine!
    return (a - b) # Modifying code line to trigger engine

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
