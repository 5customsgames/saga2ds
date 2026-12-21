"""CLI translation editor/helper: stats, list, CSV export/import, and JSON batch apply."""
from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
TR_DIR = ROOT / "translations"


def load_bucket(bucket: str) -> dict:
    return json.loads((TR_DIR / f"{bucket}.json").read_text(encoding="utf-8"))


def save_bucket(bucket: str, data: dict):
    (TR_DIR / f"{bucket}.json").write_text(
        json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8"
    )


def cmd_stats(_args):
    for bucket in ("dmst", "msb", "dngc", "dcpb", "bin_tables"):
        d = load_bucket(bucket)
        c = Counter(e.get("translation_status", "untranslated") for e in d["entries"])
        print(f"  {bucket:10s}: {d['count']:5d} total | {dict(c)}")


def cmd_list(args):
    d = load_bucket(args.bucket)
    shown = 0
    for e in d["entries"]:
        if args.file and args.file not in e["source_file"]:
            continue
        if args.status and e.get("translation_status") != args.status:
            continue
        print(f"{e['id']} | JA={e['ja']!r} | EN={e['en']!r} | FR={e['fr']!r}")
        shown += 1
        if args.limit and shown >= args.limit:
            break
    print(f"-- {shown} entries shown --")


def cmd_export_csv(args):
    d = load_bucket(args.bucket)
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    fields = ["id", "source_file", "offset", "pointer_address", "ja", "en", "fr", "context", "translation_status", "validation_status"]
    with out.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for e in d["entries"]:
            if args.file and args.file not in e["source_file"]:
                continue
            w.writerow(e)
    print(f"Exported {args.bucket} -> {out}")


def cmd_import_csv(args):
    d = load_bucket(args.bucket)
    by_id = {e["id"]: e for e in d["entries"]}
    updated = 0
    with Path(args.csv_in).open("r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            e = by_id.get(row["id"])
            if not e:
                continue
            if row.get("fr", "") != e.get("fr", ""):
                e["fr"] = row["fr"]
                if row.get("translation_status"):
                    e["translation_status"] = row["translation_status"]
                elif e["fr"]:
                    e["translation_status"] = "translated"
                updated += 1
    save_bucket(args.bucket, d)
    print(f"Imported {updated} updated entries into {args.bucket}.json")


def main():
    ap = argparse.ArgumentParser(description="SaGa 2 FR translation editor CLI")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("stats")
    p_list = sub.add_parser("list")
    p_list.add_argument("bucket")
    p_list.add_argument("--file", default="")
    p_list.add_argument("--status", default="")
    p_list.add_argument("--limit", type=int, default=0)
    p_exp = sub.add_parser("export-csv")
    p_exp.add_argument("bucket")
    p_exp.add_argument("out")
    p_exp.add_argument("--file", default="")
    p_imp = sub.add_parser("import-csv")
    p_imp.add_argument("bucket")
    p_imp.add_argument("csv_in")
    args = ap.parse_args()
    {"stats": cmd_stats, "list": cmd_list, "export-csv": cmd_export_csv, "import-csv": cmd_import_csv}[args.cmd](args)


if __name__ == "__main__":
    main()
