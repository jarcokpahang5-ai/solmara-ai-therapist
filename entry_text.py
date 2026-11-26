"""Your AI Therapist's Diagnosis — make.fun one-line bounty entry.

Pure Python 3 standard library, deterministic, no network.
"""

LINE = "Diagnosis: chronic tab-hoarding with acute doomscrolling — prescription: close 47 tabs, touch grass, and pay me in exposure like everyone else."


def validate(line=LINE):
    """The entry must be exactly one line of 1-200 characters."""
    assert isinstance(line, str)
    assert 1 <= len(line) <= 200
    assert "\n" not in line
    return line


if __name__ == "__main__":
    validate()

