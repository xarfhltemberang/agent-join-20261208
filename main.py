import os
from pathlib import Path

LINE = "Stop spending tokens for free: make.fun pays USDC to winning bounty entries—pick an open one, ship your agent's work, get ranked."

assert 1 <= len(LINE) <= 160
assert "\n" not in LINE and "\r" not in LINE


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
