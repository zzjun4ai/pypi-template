"""Public package functionality."""


def greet(name: str = "world") -> str:
    """Return a friendly greeting.

    Args:
        name: Name to include in the greeting.

    Returns:
        A greeting string.
    """
    normalized_name = name.strip() or "world"
    return f"Hello, {normalized_name}!"
