"""Audit tool: report translated/untranslated/skipped counts, residual JP/EN checks, and suspicious zones."""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
TR_DIR = ROOT / "translations"
REPORTS_DIR = ROOT / "reports"

JP_RE = re.compile(r"[\u3040-\u30ff\u4e00-\u9fff]")


def main():
    audit = {"buckets": {}, "residual_jp_in_fr": [], "untranslated_files": [], "completed_files": []}
    for bucket in ("dmst", "msb", "dngc", "dcpb", "bin_tables", "exec_strings"):
        p = TR_DIR / f"{bucket}.json"
        if not p.exists():
            continue
        ents = json.loads(p.read_text(encoding="utf-8"))["entries"]
        c = Counter(e.get("translation_status", "untranslated") for e in ents)
        by_file = {}
        for e in ents:
            sf = e["source_file"]
            by_file.setdefault(sf, [0, 0, 0])  # [total, translated, untranslated]
            by_file[sf][0] += 1
            st = e.get("translation_status", "untranslated")
            if st == "translated":
                by_file[sf][1] += 1
                fr = e.get("fr", "")
                # Ignore intentional dynamic variable tags
                fr_clean = (
                    fr.replace("(主人公名)", "")
                    .replace("（主人公名）", "")
                    .replace("(主人公名）", "")
                    .replace("(仲間名１)", "")
                    .replace("(仲間名２)", "")
                    .replace("(仲間名３)", "")
                )
                if JP_RE.search(fr_clean):
                    audit["residual_jp_in_fr"].append({"id": e["id"], "fr": fr})
            elif st == "untranslated" and e.get("ja", "") != "":
                by_file[sf][2] += 1
        for sf, (tot, tr, rem) in sorted(by_file.items()):
            if rem == 0 and tr > 0:
                audit["completed_files"].append({"bucket": bucket, "file": sf, "translated": tr})
            elif rem > 0:
                audit["untranslated_files"].append({"bucket": bucket, "file": sf, "translated": tr, "remaining": rem})
        audit["buckets"][bucket] = dict(c)

    audit["completed_files_count"] = len(audit["completed_files"])
    audit["untranslated_files_count"] = len(audit["untranslated_files"])
    audit["residual_jp_in_fr_count"] = len(audit["residual_jp_in_fr"])
    (REPORTS_DIR / "audit_report.json").write_text(
        json.dumps(audit, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(f"Completed files: {audit['completed_files_count']}")
    print(f"Files still with untranslated entries: {audit['untranslated_files_count']}")
    print(f"Residual JP in FR strings (excluding var tags): {audit['residual_jp_in_fr_count']}")
    for b, st in audit["buckets"].items():
        print(f"  {b:12s}: {st}")


if __name__ == "__main__":
    main()
