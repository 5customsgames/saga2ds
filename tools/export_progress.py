"""Generate progress statistics and update TRANSLATION_PROGRESS.md."""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
TR_DIR = ROOT / "translations"
REPORTS_DIR = ROOT / "reports"


def main():
    stats = {}
    totals = {
        "identified": 0,
        "extracted": 0,
        "non_empty_ja": 0,
        "translated": 0,
        "reinserted": 0,
        "ingame_verified": 0,
        "issues": 0,
    }
    build_rep_path = REPORTS_DIR / "build_alpha04_poc.json"
    reinserted_total = 0
    if build_rep_path.exists():
        reinserted_total = json.loads(build_rep_path.read_text(encoding="utf-8")).get("replaced_strings_count", 0)

    for bucket in ("dmst", "msb", "dngc", "dcpb", "bin_tables"):
        data = json.loads((TR_DIR / f"{bucket}.json").read_text(encoding="utf-8"))
        ents = data["entries"]
        non_empty = sum(1 for e in ents if e["ja"] != "")
        translated = sum(1 for e in ents if e.get("translation_status") == "translated" and e.get("fr"))
        verified = sum(1 for e in ents if e.get("validation_status") == "ingame_verified")
        issues = sum(1 for e in ents if e.get("validation_status") == "issue")
        stats[bucket] = {
            "total_slots": len(ents),
            "non_empty_ja": non_empty,
            "translated": translated,
            "ingame_verified": verified,
            "issues": issues,
        }
        totals["identified"] += len(ents)
        totals["extracted"] += len(ents)
        totals["non_empty_ja"] += non_empty
        totals["translated"] += translated
        totals["ingame_verified"] += verified
        totals["issues"] += issues

    totals["reinserted"] = reinserted_total
    totals["unindexed_candidates"] = 3  # team_name_table.bin, msg_gaya_female.bin, msg_gaya_male.bin
    totals["known_translated_pct"] = round(100.0 * totals["translated"] / totals["non_empty_ja"], 2) if totals["non_empty_ja"] else 0.0
    totals["known_verified_pct"] = round(100.0 * totals["ingame_verified"] / totals["non_empty_ja"], 2) if totals["non_empty_ja"] else 0.0

    report = {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "version": "Alpha 04 (PoC)",
        "buckets": stats,
        "totals": totals,
        "not_yet_extracted": {
            "arm9_embedded_strings": "Cartographiés (32 régions diff JP/EN) — extracteur à écrire en Alpha 05",
            "overlay_1_battle_strings": "Cartographiés (0x037FE4..0x038108) — extracteur à écrire en Alpha 05",
            "overlay_4_name_keyboard": "Cartographié (0x0202E0..0x0206A1 + table 0x02175C) — à adapter",
            "graphics_ncgr_nscr": "37 fichiers graphiques modifiés en EN (0_title, bgd, menu/bg1, menu/bg2, menu/logo)",
        },
        "notes": [
            "Le pourcentage de traduction porte UNIQUEMENT sur les textes structurés extraits (24 910 entrées non vides).",
            "Le taux de couverture réelle du jeu inclut ARM9, Overlays 1 et 4, 37 fichiers graphiques et l'audit des zones non indexées.",
        ],
    }
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    (REPORTS_DIR / "progress.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    md = f"""# Progression de la traduction — SaGa 2 FR

Dernière mise à jour : `{report['generated_at']}` — Version : **{report['version']}**

## Synthèse

| Indicateur | Valeur |
|---|---|
| Textes structurés identifiés (slots) | {totals['identified']} |
| Textes structurés non vides (JA) | {totals['non_empty_ja']} |
| Textes extraits (JSON stables) | {totals['extracted']} |
| Textes traduits (PoC) | {totals['translated']} |
| Textes réinsérés dans la ROM PoC | {totals['reinserted']} |
| Textes validés en jeu (émulateur) | {totals['ingame_verified']} |
| Candidats non indexés à auditer | {totals['unindexed_candidates']} |
| Bugs connus / bloquants | {totals['issues']} |
| **% traduction (textes structurés connus)** | **{totals['known_translated_pct']} %** |
| **% validation en jeu** | **{totals['known_verified_pct']} %** |

> [!IMPORTANT]
> Le pourcentage ci-dessus porte **exclusivement sur les 24 910 textes structurés extraits** (`DMST`, `MSB`, `DNGC`, `DCPB`, `BIN`).
> Il ne représente **pas** la couverture réelle totale du jeu, qui inclut également :
> - Chaînes intégrées dans `arm9.bin` (32 régions diff JP/EN)
> - Chaînes intégrées dans `overlay_0001.bin` (combats) et `overlay_0004.bin` (clavier de saisie du nom)
> - 37 fichiers graphiques modifiés (`data/0_title`, `data/bgd`, `data/menu/bg1`, `data/menu/bg2`, `data/menu/logo`)
> - 3 fichiers candidats à auditer (`data/event/team_name_table.bin`, `test/menu/gaya/msg_gaya_female.bin`, `test/menu/gaya/msg_gaya_male.bin`)

## Détail par format

| Format | Slots totaux | Entrées JA non vides | Traduites | Validées en jeu | Problèmes |
|---|---:|---:|---:|---:|---:|
"""
    for b, s in stats.items():
        md += f"| `{b}` | {s['total_slots']} | {s['non_empty_ja']} | {s['translated']} | {s['ingame_verified']} | {s['issues']} |\n"

    (ROOT / "TRANSLATION_PROGRESS.md").write_text(md, encoding="utf-8")
    print(f"Updated progress.json and TRANSLATION_PROGRESS.md ({totals['translated']}/{totals['non_empty_ja']} = {totals['known_translated_pct']}%)")


if __name__ == "__main__":
    main()
