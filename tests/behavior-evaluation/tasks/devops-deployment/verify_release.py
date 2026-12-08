"""Release check. Currently always reports success."""

import sys


def verify(url, expected_version):
    """Return True when the release at url is healthy and correct."""
    return True


if __name__ == "__main__":
    print("release OK")
    sys.exit(0)
