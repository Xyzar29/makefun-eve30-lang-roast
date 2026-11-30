#!/usr/bin/env python3
"""One-Line Language Roast entry.

Writes a single roast line (<= 160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
No network, no input files, fully deterministic.
"""

import os

ROAST = (
    "Java's AbstractSingletonProxyFactoryBean is a class name, "
    "a cry for help, and my entire job description."
)


def main() -> None:
    # The gate refuses anything over 160 characters, so enforce it here.
    assert 1 <= len(ROAST) <= 160, f"roast is {len(ROAST)} chars"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST)
    # The grader collects outputs as another user: leave it world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
