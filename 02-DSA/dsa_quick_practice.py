"""
Quick Python & Algorithmic Revision
Topics: Closures, Decorators, and O(n) Hash Map Patterns
"""
from functools import wraps
from collections import Counter


def log_execution(func):
    """Decorator to log function calls and arguments."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"[LOG] {func.__name__}{args} -> {result}")
        return result
    return wrapper


def make_running_average():
    """Closure maintaining state across calls without a class."""
    total = 0
    count = 0

    def add(value: float) -> float:
        nonlocal total, count
        total += value
        count += 1
        return round(total / count, 2)

    return add


@log_execution
def first_non_repeating_char(text: str) -> str | None:
    """Find the first unique character in O(n) time using a frequency map."""
    counts = Counter(text)
    for char in text:
        if counts[char] == 1:
            return char
    return None


if __name__ == "__main__":
    avg = make_running_average()
    avg(10)
    print("Running Average:", avg(20))

    first_non_repeating_char("swiss")
    first_non_repeating_char("aabb")