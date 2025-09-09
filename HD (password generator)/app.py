#!/usr/bin/env python3
import argparse
import string
import secrets
import sys
from random import SystemRandom

SECURE_RANDOM = SystemRandom()  # for secure shuffle

LOWER = string.ascii_lowercase
UPPER = string.ascii_uppercase
DIGIT = string.digits
SYMBOL = "!@#$%^&*()-_=+[]{};:,.<>?/"

def gen_weak(length: int) -> str:
    """Weak: lowercase only (intentionally simple)."""
    if length < 1:
        raise ValueError("Length must be >= 1")
    charset = LOWER
    return "".join(secrets.choice(charset) for _ in range(length))

def gen_strong(length: int) -> str:
    """
    Strong: cryptographically secure.
    Guarantees at least one of each class when length >= 4.
    """
    if length < 1:
        raise ValueError("Length must be >= 1")

    groups = [LOWER, UPPER, DIGIT, SYMBOL]
    all_chars = "".join(groups)

    # If length >= 4, ensure at least one from each group, then fill the rest.
    if length >= 4:
        pwd_chars = [
            secrets.choice(LOWER),
            secrets.choice(UPPER),
            secrets.choice(DIGIT),
            secrets.choice(SYMBOL),
        ]
        remaining = length - 4
        pwd_chars += [secrets.choice(all_chars) for _ in range(remaining)]
        SECURE_RANDOM.shuffle(pwd_chars)  # secure shuffle
        return "".join(pwd_chars)
    else:
        # For very short passwords, just draw from full set.
        return "".join(secrets.choice(all_chars) for _ in range(length))

def build_parser() -> argparse.ArgumentParser:
    desc = (
        "Password generator.\n\n"
        "Modes:\n"
        "  strong  - uses cryptographically secure randomness; includes upper/lower/digit/symbol\n"
        "  weak    - lowercase letters only (intentionally simple)\n\n"
        "Examples:\n"
        "  python app.py strong --length 16\n"
        "  python app.py weak   --length 8\n"
        "  python app.py --help\n"
    )
    p = argparse.ArgumentParser(
        prog="passgen",
        description=desc,
        formatter_class=argparse.RawTextHelpFormatter,
    )
    p.add_argument(
        "mode",
        choices=["strong", "weak"],
        help="Choose password strength."
    )
    p.add_argument(
        "-l", "--length",
        type=int,
        default=None,
        help="Password length (default: 16 for strong, 8 for weak)."
    )
    return p

def main(argv=None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    # defaults by mode
    length = args.length
    if length is None:
        length = 16 if args.mode == "strong" else 8

    try:
        if args.mode == "strong":
            print(gen_strong(length))
        else:
            print(gen_weak(length))
        return 0
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())