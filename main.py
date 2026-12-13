"""Write the one-line review of being human to entry.txt."""

import os

ENTRY = (
    "No cancel button, rent respawns monthly, and my knees "
    "started buffering at thirty — would not renew, two stars."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
