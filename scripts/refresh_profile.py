from datetime import datetime, timezone
from pathlib import Path
import re

README = Path(__file__).resolve().parents[1] / "README.md"
MARKER = re.compile(r"<!-- PROFILE_REFRESH: \d{4}-\d{2}-\d{2} -->")


def main() -> None:
    content = README.read_text(encoding="utf-8")
    updated, count = MARKER.subn(
        f"<!-- PROFILE_REFRESH: {datetime.now(timezone.utc).date().isoformat()} -->",
        content,
        count=1,
    )
    if count != 1:
        raise RuntimeError("README refresh marker is missing or malformed")
    README.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
