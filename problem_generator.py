import random

def generate_problem(level="easy", operation="addition"):
    ranges = {
        "easy": (1, 10),
        "medium": (10, 50),
        "hard": (50, 100)
    }
    low, high = ranges.get(level, (1, 10))
    a, b = random.randint(low, high), random.randint(low, high)

    if operation == "addition":
        question = f"What is {a} + {b}?"
        answer = a + b
    elif operation == "subtraction":
        if level == "easy" and a < b:
            a, b = b, a  # Swap to avoid negative result
        question = f"What is {a} - {b}?"
        answer = a - b
    elif operation == "multiplication":
        question = f"What is {a} × {b}?"
        answer = a * b
    elif operation == "division":
        b = random.randint(1, high)  # avoid division by zero
        a = b * random.randint(low, high)  # ensure clean division
        question = f"What is {a} ÷ {b}?"
        answer = a // b
    else:
        question, answer = "Invalid operation", None

    return question, answer