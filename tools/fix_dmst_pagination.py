"""Paginate any DMST dialogue page with > 2 explicit lines using \\p page breaks.

The Nintendo DS speech bubble in SaGa 2 displays strictly 2 lines per page and does NOT
auto-scroll vertically. Any page with 3+ lines separated by \\n clips below the bubble.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
DMST_PATH = ROOT / "translations/dmst.json"


def paginate_page(lines: list[str]) -> list[str]:
    """Split a list of >2 lines into \\p-separated pages of at most 2 lines each."""
    pages: list[str] = []
    i = 0
    while i < len(lines):
        rem = len(lines) - i
        if rem <= 2:
            pages.append("\\n".join(lines[i:]))
            break
        # Prefer breaking after line i if it ends a sentence (matches original JP/EN rhythm: 1 + 2)
        if rem == 3 and lines[i].rstrip().endswith((".", "!", "?", "…", "»")):
            pages.append(lines[i])
            i += 1
        else:
            pages.append("\\n".join(lines[i : i + 2]))
            i += 2
    return pages


def main() -> None:
    data = json.loads(DMST_PATH.read_text(encoding="utf-8"))
    fixed = 0
    samples: list[tuple[str, str, str]] = []
    for e in data["entries"]:
        fr = e.get("fr", "")
        if not fr or e.get("translation_status") == "skipped":
            continue
        pages = fr.split("\\p")
        new_pages: list[str] = []
        changed = False
        for pg in pages:
            lines = pg.split("\\n")
            if len(lines) > 2:
                new_pages.extend(paginate_page(lines))
                changed = True
            else:
                new_pages.append(pg)
        if changed:
            new_fr = "\\p".join(new_pages)
            if len(samples) < 10 or e["id"] == "dmst:data/msg/world_001.mst:0008:00":
                samples.append((e["id"], fr, new_fr))
            e["fr"] = new_fr
            fixed += 1

    # Verify zero >2-line pages remain
    remaining = 0
    for e in data["entries"]:
        fr = e.get("fr", "")
        if not fr or e.get("translation_status") == "skipped":
            continue
        for pg in fr.split("\\p"):
            if len(pg.split("\\n")) > 2:
                remaining += 1
                break
    assert remaining == 0, f"Still {remaining} overflowing pages!"

    DMST_PATH.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Fixed {fixed} DMST entries -> remaining >2-line pages: {remaining}")
    print("\nSamples:")
    for eid, old, new in samples:
        print(f"  {eid}")
        print(f"    OLD: {old!r}")
        print(f"    NEW: {new!r}")


if __name__ == "__main__":
    main()
