# SPDX-License-Identifier: MIT
"""Write the houseplant's one-sentence excuse to entry.txt."""

import os
from pathlib import Path

EXCUSE = (
    "After 12 days, 2 thimbles of water and a radiator set to 28 degrees, "
    "I did not die, I resigned and left my leaves as the notice period."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    default = Path("/output")
    if default.is_dir():
        return default
    return Path(__file__).resolve().parent


def check_excuse(text: str) -> str:
    if not 1 <= len(text) <= 200:
        raise ValueError("excuse must be 1 to 200 characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    return text


def main() -> None:
    os.umask(0o022)
    check_excuse(EXCUSE)
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
