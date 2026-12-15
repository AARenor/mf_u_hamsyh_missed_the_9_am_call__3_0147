import os
import sys
from pathlib import Path

TEXT = "I was dressed with coffee made at 8:45. Then the dog shut the balcony door on me. The dog is fine. I'm mostly fine."


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    path = Path(output_dir())
    path.mkdir(parents=True, exist_ok=True)
    (path / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
