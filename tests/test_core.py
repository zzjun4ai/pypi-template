from pypi_template import greet


def test_greet_with_name() -> None:
    assert greet("PyPI") == "Hello, PyPI!"


def test_greet_uses_default_for_blank_name() -> None:
    assert greet("   ") == "Hello, world!"
