"""Short-code generation (base62) and URL validation."""

import random
import re

ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
BASE = len(ALPHABET)

URL_RE = re.compile(r"^https?://[^\s]+$")


def generate_code(seed: int | None = None, length: int = 6) -> str:
    """Return a random base62 code of the given length."""
    rng = random.Random(seed) if seed is not None else random
    return "".join(rng.choice(ALPHABET) for _ in range(length))


def is_valid_url(value: str) -> bool:
    return bool(URL_RE.match(value.strip()))
