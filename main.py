"""Write a dependable, newline-free Monday replacement for the grader.
Kickoff was chosen because it sounds brisk, memorable, and natural in speech.
"""

import hashlib
import os
import tempfile
from pathlib import Path

LINE = "Kickoff"
CHAR_LIMIT = 20


def _resolve_output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        path = Path(env_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path
    try:
        out = Path("out")
        out.mkdir(parents=True, exist_ok=True)
        return out
    except OSError:
        return Path(tempfile.mkdtemp(prefix="makefun-one-word-for-monday-b652034d-"))


def validate(path: Path) -> None:
    data = path.read_bytes()
    text = data.decode("utf-8")
    if text != LINE:
        raise ValueError("entry.txt content does not match LINE")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError("word length must be between 1 and 20 characters")
    if " " in text:
        raise ValueError("word must contain no spaces")
    if "\n" in text or "\r" in text:
        raise ValueError("word must be a single line")
    if text.endswith("\n"):
        raise ValueError("word must not have a trailing newline")
    if text != text.strip():
        raise ValueError("word must not have leading or trailing whitespace")


def main() -> None:
    out_dir = _resolve_output_dir()
    entry = out_dir / "entry.txt"
    entry.write_bytes(LINE.encode("utf-8"))
    validate(entry)
    print(hashlib.sha256(LINE.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
