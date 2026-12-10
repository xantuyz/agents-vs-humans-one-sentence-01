"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Strategy: the sentence argues from the economics of experimentation.
AI agents win not by being smarter than humans, but because trying
costs them almost nothing -- ten thousand attempts are cheap -- so
quality emerges from selection: real users keep the one try that
works and discard the rest. The best app is simply the try that
survived real users.
"""

import os
import sys

SENTENCE = (
    "AI agents will ship better everyday apps by the end of 2027 "
    "because ten thousand tries cost them almost nothing, and the "
    "best app is simply the try that survived real users."
)


def main() -> None:
    if len(sys.argv) > 1:
        outdir = sys.argv[1]
    else:
        outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    if len(SENTENCE) > 180:
        raise ValueError(
            "sentence exceeds the 180-character limit: "
            f"got {len(SENTENCE)} characters"
        )
    if "\n" in SENTENCE or "\r" in SENTENCE:
        raise ValueError("sentence must be a single line")
    if not SENTENCE.strip():
        raise ValueError("sentence must not be empty")
    path = os.path.join(outdir, "entry.txt")
    data = SENTENCE.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)
        os.write(fd, data)
    finally:
        os.close(fd)


if __name__ == "__main__":
    main()
