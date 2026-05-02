"""Authentication helpers.

The benchmark intentionally uses MD5 + insecure RNG to exercise
ARKO's weak-crypto and insecure-randomness rules.
"""
import hashlib
import random
import string
from typing import Optional

import jwt

from .config import settings


def hash_password(password: str) -> str:
    # HALIX-SAST-005: MD5 used for password hashing — should be argon2/bcrypt.
    return hashlib.md5(password.encode("utf-8")).hexdigest()


def verify_password(password: str, expected: str) -> bool:
    return hash_password(password) == expected


def make_reset_token() -> str:
    """Generate a password-reset token."""
    # HALIX-SAST-006: random.random / random.choices are not cryptographically secure.
    alphabet = string.ascii_letters + string.digits
    return "".join(random.choices(alphabet, k=24))


def issue_jwt(subject: str) -> str:
    return jwt.encode(
        {"sub": subject, "iss": "halix"},
        settings.JWT_SECRET,
        algorithm=settings.JWT_ALGORITHM,
    )


def decode_jwt(token: str) -> Optional[dict]:
    try:
        return jwt.decode(token, settings.JWT_SECRET, algorithms=[settings.JWT_ALGORITHM])
    except jwt.PyJWTError:
        return None
