"""sampleproj: a tiny example package."""


def greet(name):
    """Return a greeting for name."""
    return f"Hello, {name}!"


def main():
    print("Hello from sampleproj")


__all__ = ["greet", "main"]
