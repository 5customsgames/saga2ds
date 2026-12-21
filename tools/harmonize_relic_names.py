"""Harmonize Relic terminology across legend_name.bin, item_help.bin, DMST, and DCPB.

User decision:
- Keep "Magi ..." for the 8 stat/elemental Magis (align legend_name.bin + dialogues).
- Align the other 16 divergent Relics (and Miroir des Esprits) on legend_name.bin.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
TR_DIR = ROOT / "translations"

# Canonical target names keyed by exact JP string in legend_name.bin
CANON_MAP: dict[str, str] = {
    # 8 Magis -> keep "Magi ..."
    "力のマギ": "Magi Force",
    "素早さのマギ": "Magi Agilité",
    "魔力のマギ": "Magi Magie",
    "防御のマギ": "Magi Défense",
    "炎のマギ": "Magi Feu",
    "氷のマギ": "Magi Glace",
    "稲妻のマギ": "Magi Foudre",
    "毒のマギ": "Magi Poison",
    # 16 other Relics -> align on legend_name.bin
    "イージスの盾": "Bouclier Égide",
    "女神の心臓": "Cœur de la Déesse",
    "精霊の鏡": "Miroir des Esprits",
    "天使の翼": "Ailes d’Ange",
    "かまいたちの鎌": "Faucille Kamaitachi",
    "巨人のつるはし": "Pioche du Géant",
    "竜の角笛": "Cor du Dragon",
    "幻惑のお香": "Encens envoûtant",
    "聖なるお守り": "Amulette sacrée",
    "大地の身体": "Corps d’Argile",
    "月兎の耳": "Oreilles du Lapin lunaire",
    "大樹の葉": "Feuille d’Yggdrasil",
    "太陽の松明": "Torche solaire",
    "風の道標": "Girouette des Vents",
    "奇跡の羅針盤": "Boussole miraculeuse",
    "犬神の像": "Statue d’Inugami",
    "神木の杖": "Bâton de l’Arbre divin",
}

# Known old shortened strings inside DMST/DCPB dialogues -> canonical name
DIALOGUE_REPLACERS: list[tuple[str, str]] = [
    ("« Magi Force »", "« Magi Force »"),  # unchanged
    ("« Égide »", "« Bouclier Égide »"),
    ("« Cœur Déesse »", "« Cœur de la Déesse »"),
    ("« Miroir esprit »", "« Miroir des Esprits »"),
    ("« Ailes d’ange »", "« Ailes d’Ange »"),
    ("« Faux du vent »", "« Faucille Kamaitachi »"),
    ("« Pioche géant »", "« Pioche du Géant »"),
    ("« Cor du dragon »", "« Cor du Dragon »"),
    ("« Encens illu. »", "« Encens envoûtant »"),
    ("« Amulette sac. »", "« Amulette sacrée »"),
    ("« Poupée argile »", "« Corps d’Argile »"),
    ("« Oreilles lune »", "« Oreilles du Lapin lunaire »"),
    ("« Feuille arbre »", "« Feuille d’Yggdrasil »"),
    ("« Torche soleil »", "« Torche solaire »"),
    ("« Girouette »", "« Girouette des Vents »"),
    ("« Boussole mir. »", "« Boussole miraculeuse »"),
    ("« Statue Inugami »", "« Statue d’Inugami »"),
    ("« Bâton sacré » obtenu !", "« Bâton de l’Arbre divin » obtenu !"),
    ("« Bâton sacré » obtenue !", "« Bâton de l’Arbre divin » obtenu !"),
    ("« Bâton sacré »", "« Bâton de l’Arbre divin »"),
    ("« Oreilles du Lapin lunaire » obtenues !", "« Oreilles du Lapin lunaire » obtenues !"),
]


def main() -> None:
    dngc_p = TR_DIR / "dngc.json"
    dngc = json.loads(dngc_p.read_text(encoding="utf-8"))
    n_legend = 0
    n_item = 0
    for e in dngc["entries"]:
        ja = e.get("ja", "").strip()
        if ja not in CANON_MAP:
            continue
        canon = CANON_MAP[ja]
        if e["source_file"] == "data/item/legend_name.bin" and e["id"].endswith(":0"):
            if e.get("fr") != canon:
                e["fr"] = canon
                n_legend += 1
        elif e["source_file"] == "data/item/item_help.bin" and e["id"].endswith(":0"):
            if e.get("fr") != canon:
                e["fr"] = canon
                n_item += 1
    dngc_p.write_text(json.dumps(dngc, indent=2, ensure_ascii=False), encoding="utf-8")

    # Update DMST & DCPB dialogues
    n_dlg = 0
    for fname in ("dmst.json", "dcpb.json"):
        p = TR_DIR / fname
        data = json.loads(p.read_text(encoding="utf-8"))
        changed = False
        for e in data["entries"]:
            fr = e.get("fr", "")
            if not fr:
                continue
            new_fr = fr
            # Replace « old » patterns in Relic messages
            for old, new in DIALOGUE_REPLACERS:
                if old != new and old in new_fr:
                    new_fr = new_fr.replace(old, new)
            # Also guarantee exact canonical name inside any "秘宝『X』" message
            m = re.search(r"秘宝『([^』]+)』", e.get("ja", ""))
            if m and m.group(1) in CANON_MAP:
                canon = CANON_MAP[m.group(1)]
                if canon.lower() not in new_fr.lower():
                    # Replace whatever is between « and » in obtained message
                    new_fr = re.sub(r"«\s*[^»]+\s*»", f"« {canon} »", new_fr, count=1)
            if new_fr != fr:
                e["fr"] = new_fr
                n_dlg += 1
                changed = True
        if changed:
            p.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

    # Verify zero mismatches remain
    mismatches = 0
    for e in dngc["entries"]:
        ja = e.get("ja", "").strip()
        if ja in CANON_MAP:
            if e["source_file"] in ("data/item/legend_name.bin", "data/item/item_help.bin") and e["id"].endswith(":0"):
                if e.get("fr") != CANON_MAP[ja]:
                    print("MISMATCH:", e["id"], e.get("fr"), "vs", CANON_MAP[ja])
                    mismatches += 1
    for fname in ("dmst.json", "dcpb.json"):
        data = json.loads((TR_DIR / fname).read_text(encoding="utf-8"))
        for e in data["entries"]:
            m = re.search(r"秘宝『([^』]+)』", e.get("ja", ""))
            if m and m.group(1) in CANON_MAP:
                canon = CANON_MAP[m.group(1)]
                if canon.lower() not in e.get("fr", "").lower():
                    print("DLG MISMATCH:", e["id"], repr(e.get("fr")), "expected", canon)
                    mismatches += 1

    print(f"Updated: legend_name={n_legend}, item_help={n_item}, dialogues={n_dlg} | Remaining mismatches: {mismatches}")
    assert mismatches == 0


if __name__ == "__main__":
    main()
