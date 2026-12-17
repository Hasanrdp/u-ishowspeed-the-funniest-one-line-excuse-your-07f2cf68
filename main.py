"""One funny line, in the umbrella's own voice, written to /output/entry.txt."""

import hashlib
import os

EXPECTED_BYTES = 172
EXPECTED_SHA256 = "741ea2d37f254b1d11a7ff805f324d08978e4d0d6326d7fa406d2f795c945d41"

LINE = (
    "I didn't vanish — you bent my ribs against the wind, forgot me in a café, "
    "then left me in a taxi, where the driver now keeps me by his door like I "
    "matter. We're engaged."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    raw = LINE.encode("utf-8")
    assert len(raw) == EXPECTED_BYTES, len(raw)
    assert hashlib.sha256(raw).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
