"""Session-expired one-liner.

Writes a single 140-character expired-session notice to /output/entry.txt.

The line treats the login screen as a kidnapper: the work you did not save
is the hostage, and the only currencies it takes are your password and
whatever dignity you have left.
"""

from pathlib import Path

LINE = (
    "Your session has expired. Your unsaved work is now being held for "
    "ransom by a login screen that accepts only your password and your dignity."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
