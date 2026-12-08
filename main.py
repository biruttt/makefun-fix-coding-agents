#!/usr/bin/env python3
"""Entry program for make.fun: writes exactly one text to /output/entry.txt.

Runs with the Python 3.13 runtime, standard library only, no network.
The output path defaults to /output/entry.txt (the harness path) and can be
overridden with the OUTPUT_PATH environment variable for local testing.
"""
import os

# The entry itself: one sentence that forces a coding agent to verify its
# own work before declaring a task done. It names the evidence (the exact
# test output, pass or fail) instead of a vague claim of success, and it
# covers the case where tests cannot run at all, so the agent must say so
# rather than pretend the work is verified.
ENTRY_TEXT = "Before declaring any task done, run the project's own tests and quote the exact failing or passing output; if a test cannot run, say so instead of claiming success."

def main():
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
