#!/usr/bin/env python3
"""Write the one-line late excuse entry to MAKEFUN_OUTPUT_DIR/entry.txt.

The line won a 12-candidate tournament (Groq cross-rank Borda, agy final
in both orders); see the api-review log for the full bracket.
"""
import os
import stat
from pathlib import Path

ENTRY = (
    "The toaster is still smoking and my wife is holding "
    "the fire extinguisher like a scepter."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert ENTRY.strip() == ENTRY
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(out_file, 0o644)
    # Re-read and verify exactly what the gate will see.
    written = out_file.read_text(encoding="utf-8")
    assert written == ENTRY + "\n"
    lines = written.splitlines()
    assert len(lines) == 1 and 1 <= len(lines[0]) <= 120
    assert stat.S_IMODE(out_file.stat().st_mode) == 0o644
    print(f"wrote {len(lines[0])} chars to {out_file}")


if __name__ == "__main__":
    main()
