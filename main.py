"""make.fun entry: One-Star Reviews of Planet Earth.

Writes the funniest one-line 1-star review of Planet Earth,
at most 159 characters, to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

ENTRY = "One star. Rented a planet, got charged extra for the weather, the Wi-Fi barely reaches the countryside, and the landlord never answers. Would not orbit again."

MAX_CHARS = 159


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, (
        f"entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
