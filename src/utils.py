def add(a, b):
    try:
        return a + b
    except TypeError:
        return "Invalid input"

def subtract(a, b):
    try:
        return a - b
    except TypeError:
        return "Invalid input"

def multiply(a, b):
    try:
        return a * b
    except TypeError:
        return "Invalid input"