"""Apply a surgical Alpha 04 French proof-of-concept test set and build a test ROM."""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rebuild_rom

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
TR_DIR = ROOT / "translations"

# Targeted early-game strings covering ALL French accented chars & typography:
# à â ä æ ç é è ê ë î ï ô ö œ ù û ü ÿ À Â Ä Æ Ç É È Ê Ë Î Ï Ô Ö Œ Ù Û Ü Ÿ « » ’
POC_TRANSLATIONS = {
    # Races (system.NFTR, visible immediately at character creation!)
    "msb:data/msg/chara_race_name.msb:0000": "Humain",
    "msb:data/msg/chara_race_name.msb:0001": "Ésper",
    "msb:data/msg/chara_race_name.msb:0002": "Méca",
    "msb:data/msg/chara_race_name.msb:0003": "Monstre",
    "msb:data/msg/chara_race_name.msb:0004": "Déesse",
    "msb:data/msg/chara_race_name.msb:0005": "Autre",
    # Camp menu static descriptions (system.NFTR)
    "msb:data/msg/camp_static_msg.msb:0000": "Utiliser les objets et capacités équipés.",
    "msb:data/msg/camp_static_msg.msb:0001": "Changer l’équipement des héros.",
    "msb:data/msg/camp_static_msg.msb:0002": "Gérer et réorganiser l’inventaire.",
    "msb:data/msg/camp_static_msg.msb:0003": "Consulter les objets d’événement.",
    "msb:data/msg/camp_static_msg.msb:0004": "Examiner et équiper les Reliques sacrées.",
    "msb:data/msg/camp_static_msg.msb:0005": "Vérifier les compétences d’exploration.",
    "msb:data/msg/camp_static_msg.msb:0006": "Organiser les Fils du Destin.",
    "msb:data/msg/camp_static_msg.msb:0007": "Modifier l’ordre du groupe.",
    "msb:data/msg/camp_static_msg.msb:0008": "Régler les paramètres et voir le récit.",
    "msb:data/msg/camp_static_msg.msb:0009": "Sauvegarder votre épopée à cœur ouvert.",
    # Relic names (DNGC)
    "dngc:data/item/legend_name.bin:0000:0": "Cristal de Force",
    "dngc:data/item/legend_name.bin:0001:0": "Cristal de Célérité",
    "dngc:data/item/legend_name.bin:0002:0": "Cristal d’Éther",
    "dngc:data/item/legend_name.bin:0003:0": "Cristal de Défense",
    "dngc:data/item/legend_name.bin:0004:0": "Cristal de Feu",
    # Main event title (DNGC)
    "dngc:data/event/mainevent_title.bin:0001:0": "Le Départ",
    "dngc:data/event/mainevent_title.bin:0001:1": "Le Départ",
    # Opening cutscene dialogue (world_000.mst, iwa_min.NFTR, visible in first 30 seconds!)
    "dmst:data/msg/world_000.mst:0000:00": "…(主人公名),\\n…(主人公名) !",
    "dmst:data/msg/world_000.mst:0000:01": "Père",
    "dmst:data/msg/world_000.mst:0001:00": "…Hein, hmm…\\nC’est toi, papa… ? Qu’y a-t-il ?",
    "dmst:data/msg/world_000.mst:0001:01": "…Hein, hmm…\\nC’est toi, papa… ? Qu’y a-t-il ?",
    "dmst:data/msg/world_000.mst:0001:02": "…Bip, bzzz…\\nPère… ? Quelle est la requête ?",
    "dmst:data/msg/world_000.mst:0001:03": "…Hein, hmm…\\nC’est toi, papa… ? Qu’y a-t-il ?",
    "dmst:data/msg/world_000.mst:0001:04": "…Hein, hmm…\\nPapa… ? Ça va ?",
    "dmst:data/msg/world_000.mst:0001:05": "…Hein, hmm…\\nC’est toi, papa… ? Qu’y a-t-il ?",
    "dmst:data/msg/world_000.mst:0001:06": "Héros",
    "dmst:data/msg/world_000.mst:0002:00": "(主人公名), je pars en voyage,\\nà l’autre bout de l’île.\\pGarde cette Relique « sacrée » :\\nàâäæçéèêëîïôöœùûüÿ ÀÂÄÆÇÉÈÊËÎÏÔÖŒÙÛÜŸ.",
    "dmst:data/msg/world_000.mst:0002:01": "Père",
    "dmst:data/msg/world_000.mst:0003:00": "Hé, (主人公名) !\\nRéveille-toi !!",
    "dmst:data/msg/world_000.mst:0003:01": "Père",
    # Music box (BIN fixed table)
    "bin:data/sound/sound_musicbox.bin:0000": "La légende commence",
}


def main():
    applied = 0
    for bucket in ("dmst", "msb", "dngc", "dcpb", "bin_tables"):
        path = TR_DIR / f"{bucket}.json"
        data = json.loads(path.read_text(encoding="utf-8"))
        changed = False
        for e in data["entries"]:
            if e["id"] in POC_TRANSLATIONS:
                e["fr"] = POC_TRANSLATIONS[e["id"]]
                e["translation_status"] = "translated"
                e["validation_status"] = "auto_ok"
                changed = True
                applied += 1
        if changed:
            path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"Applied {applied} / {len(POC_TRANSLATIONS)} PoC French strings.")
    rep = rebuild_rom.build_rom(
        tr_dir=TR_DIR,
        out_rom=ROOT / "work/build/saga2_fr_alpha04_poc.nds",
        inject_fonts=True,
        update_banner=True,
        verify_reopen=True,
    )
    out_rep = ROOT / "reports/build_alpha04_poc.json"
    out_rep.write_text(json.dumps(rep, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(rep, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
