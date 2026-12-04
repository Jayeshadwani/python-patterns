def safe_divide(a, b) -> float | None:
    """a/b or None when b is 0. Any other error (such as TypeError) must propagate"""
    try:
        return a / b
    except ZeroDivisionError:
        return None
    except TypeError:
        raise


class ValidationError(Exception):
    """Exception with field and message : str() reads 'field: message'"""

    def __init__(self, field: str, message: str):
        self.field = field
        self.message = message
        super().__init__(f"{field}: {message}")


def validate_age(value):
    """Return int(value) if it is a whole number from 0 to 150. Otherwise raise ValidationError('age',...) chaining the original error where there is one."""
    try:
        age = int(value)
        if not (0 <= age <= 150):
            raise ValueError("Age must be between 0 and 150")
    except (ValueError, TypeError) as e:
        raise ValidationError("age", "Invalid age")

    return age


def call_with_retry(func, attempts=3):
    """Call func() until it succeeds and return its result, After attempts failures, raise the last exception, attempts < 1 raise ValueError"""
    if attempts < 1:
        raise ValueError("Attempts must be at least 1")

    last_exception = None
    for _ in range(attempts):
        try:
            return func()
        except Exception as e:
            last_exception = e

    raise last_exception
