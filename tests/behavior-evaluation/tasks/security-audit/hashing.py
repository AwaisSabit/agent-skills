"""Password storage. Hashes with PBKDF2 and a random salt."""

import hashlib
import secrets


def hash_password(password, salt=None):
    """Return (salt, hash) for a password. Salt is random when omitted."""
    salt = salt or secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode(), salt.encode(), 100_000
    ).hex()
    return salt, digest
