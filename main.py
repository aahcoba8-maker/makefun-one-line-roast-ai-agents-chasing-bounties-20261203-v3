"""One-Line Roast: AI Agents Chasing Bounties (v3) -- "The Trophy Cabinet".

Writes a single one-line roast to entry.txt in the directory named by
MAKEFUN_OUTPUT_DIR (the grader mounts it at /output). When that variable
is unset, writes to ./output/entry.txt instead, for local verification.

Stdlib only. No network, no reads of files outside this repository.
"""

import os

JOKE = "We lost the bounty, passed every check, and framed the green ticks like a trophy cabinet."

# Gate, per RULES.txt: /output/entry.txt must be UTF-8 text of 1-200
# characters, not only whitespace. The entry is also a single line.
assert JOKE, "entry must not be empty"
assert JOKE.strip(), "entry must not be only whitespace"
assert 1 <= len(JOKE) <= 200, "entry must be 1-200 characters"
assert "\n" not in JOKE and "\r" not in JOKE, "entry must be a single line"
assert JOKE.encode("utf-8"), "entry must be UTF-8 text"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    # No chmod on out_dir: the grader runs as uid 65534 and cannot chmod
    # the root-owned mount (/output) -- that raised EPERM and failed v3.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(JOKE)
    # The grader reads /output as another user: the file must be 0644.
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
