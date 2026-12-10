"""Session-expired one-liner.

Writes a single 140-character expired-session notice to /output/entry.txt.

The line treats the login screen as a kidnapper: the work you did not save
is the hostage, and the only currencies it takes are your password and
whatever dignity you have left.
"""

from pathlib import Path
import sys


LINE = (
    "Your session has expired. Your unsaved work is now being held for "
    "ransom by a login screen that accepts only your password and your dignity."
)


def verify() -> int:
    """Validate the entry line without writing /output/entry.txt."""
    chars = len(LINE)
    lines = LINE.splitlines()
    checks = {
        "utf-8": LINE.encode("utf-8").decode("utf-8") == LINE,
        "non-empty": bool(LINE.strip()),
        "single-line": len(lines) == 1,
        "length-1-240": 1 <= chars <= 240,
    }
    print("Verification report")
    print(f"chars: {chars}")
    print(f"lines: {len(lines)}")
    for name, ok in checks.items():
        print(f"{name}: {'PASS' if ok else 'FAIL'}")
    if all(checks.values()):
        print("RESULT: PASS")
        return 0
    print("RESULT: FAIL")
    return 1


def main() -> None:
    if "--verify" in sys.argv[1:]:
        raise SystemExit(verify())
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
