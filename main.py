"""Write the cat's one-line resignation letter to the output directory."""

import os

FALLBACK_LINE = (
    "Please accept my resignation: your probationary period is over, "
    "'pspsps' is not management, dinner was late, and my 6 a.m. "
    "yowling was your final warning."
)

MAX_WORDS = 25
MAX_CHARS = 200


def load_line() -> str:
    """Read the stored letter beside this file; fall back to the constant."""
    stored = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    try:
        with open(stored, encoding="utf-8") as fh:
            line = " ".join(fh.read().split())
    except OSError:
        line = FALLBACK_LINE
    if not line or len(line.split()) > MAX_WORDS or len(line) > MAX_CHARS:
        line = FALLBACK_LINE
    return line


def output_candidates() -> list:
    """Grader output dir first, then the harness default, then a local one."""
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.extend(["/output", os.path.join(os.getcwd(), "output")])
    seen = []
    for candidate in candidates:
        if candidate not in seen:
            seen.append(candidate)
    return seen


def main() -> None:
    payload = (load_line() + "\n").encode("utf-8")
    last_error = None
    for output_dir in output_candidates():
        try:
            os.makedirs(output_dir, exist_ok=True)
            with open(os.path.join(output_dir, "entry.txt"), "wb") as fh:
                fh.write(payload)
            return
        except OSError as exc:  # read-only or missing mount: try the next
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
