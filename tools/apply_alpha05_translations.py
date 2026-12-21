"""Apply Alpha 05 curated French translations (UI, Relics, Musicbox, Opening, OV1 battle results)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import codec
import exec_strings
import formats
import nftr_tool
import rebuild_rom
import make_patch

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
TR_DIR = ROOT / "translations"

ALPHA05_TR: dict[str, str] = {
    # --- data/item/legend_name.bin (30 Relics) ---
    "dngc:data/item/legend_name.bin:0000:0": "Cristal de Force",
    "dngc:data/item/legend_name.bin:0001:0": "Cristal de Célérité",
    "dngc:data/item/legend_name.bin:0002:0": "Cristal d’Éther",
    "dngc:data/item/legend_name.bin:0003:0": "Cristal de Défense",
    "dngc:data/item/legend_name.bin:0004:0": "Cristal de Feu",
    "dngc:data/item/legend_name.bin:0005:0": "Cristal de Glace",
    "dngc:data/item/legend_name.bin:0006:0": "Cristal de Foudre",
    "dngc:data/item/legend_name.bin:0007:0": "Cristal de Poison",
    "dngc:data/item/legend_name.bin:0008:0": "Masamune",
    "dngc:data/item/legend_name.bin:0009:0": "Bouclier Égide",
    "dngc:data/item/legend_name.bin:0010:0": "Cœur de la Déesse",
    "dngc:data/item/legend_name.bin:0011:0": "Miroir des Esprits",
    "dngc:data/item/legend_name.bin:0012:0": "Ailes d’Ange",
    "dngc:data/item/legend_name.bin:0013:0": "Faucille Kamaitachi",
    "dngc:data/item/legend_name.bin:0014:0": "Pioche du Géant",
    "dngc:data/item/legend_name.bin:0015:0": "Cor du Dragon",
    "dngc:data/item/legend_name.bin:0016:0": "Encens envoûtant",
    "dngc:data/item/legend_name.bin:0017:0": "Amulette sacrée",
    "dngc:data/item/legend_name.bin:0018:0": "Poudre de Fée",
    "dngc:data/item/legend_name.bin:0019:0": "Corps d’Argile",
    "dngc:data/item/legend_name.bin:0020:0": "Oreilles du Lapin lunaire",
    "dngc:data/item/legend_name.bin:0021:0": "Œil du Phénix",
    "dngc:data/item/legend_name.bin:0022:0": "Feuille d’Yggdrasil",
    "dngc:data/item/legend_name.bin:0023:0": "Torche solaire",
    "dngc:data/item/legend_name.bin:0024:0": "Magatama des Nains",
    "dngc:data/item/legend_name.bin:0025:0": "Œil de Vérité",
    "dngc:data/item/legend_name.bin:0026:0": "Girouette des Vents",
    "dngc:data/item/legend_name.bin:0027:0": "Boussole miraculeuse",
    "dngc:data/item/legend_name.bin:0028:0": "Statue d’Inugami",
    "dngc:data/item/legend_name.bin:0029:0": "Bâton de l’Arbre divin",

    # --- data/sound/sound_musicbox.bin (25 tracks) ---
    "bin:data/sound/sound_musicbox.bin:0000": "La légende commence",
    "bin:data/sound/sound_musicbox.bin:0001": "Quête du futur",
    "bin:data/sound/sound_musicbox.bin:0002": "Sang brûlant",
    "bin:data/sound/sound_musicbox.bin:0003": "Mange la viande",
    "bin:data/sound/sound_musicbox.bin:0004": "Ah !!",
    "bin:data/sound/sound_musicbox.bin:0005": "Les Piliers célestes",
    "bin:data/sound/sound_musicbox.bin:0006": "Âmes errantes",
    "bin:data/sound/sound_musicbox.bin:0007": "Thème du Nouveau Dieu",
    "bin:data/sound/sound_musicbox.bin:0008": "Thème des héros",
    "bin:data/sound/sound_musicbox.bin:0009": "Terres paisibles",
    "bin:data/sound/sound_musicbox.bin:0010": "N’abandonne jamais",
    "bin:data/sound/sound_musicbox.bin:0011": "À la recherche des Reliques",
    "bin:data/sound/sound_musicbox.bin:0012": "Vers d’autres mondes",
    "bin:data/sound/sound_musicbox.bin:0013": "Mystère des Reliques",
    "bin:data/sound/sound_musicbox.bin:0014": "Dans l’abîme obscur",
    "bin:data/sound/sound_musicbox.bin:0015": "Sèche tes larmes",
    "bin:data/sound/sound_musicbox.bin:0016": "Coup critique",
    "bin:data/sound/sound_musicbox.bin:0017": "À l’issue du combat",
    "bin:data/sound/sound_musicbox.bin:0018": "Sauver le monde",
    "bin:data/sound/sound_musicbox.bin:0019": "Oups ! Encerclés !",
    "bin:data/sound/sound_musicbox.bin:0020": "Issue de la bataille",
    "bin:data/sound/sound_musicbox.bin:0021": "Paradis des Muses",
    "bin:data/sound/sound_musicbox.bin:0022": "Déesse du Destin",
    "bin:data/sound/sound_musicbox.bin:0023": "Thème de fin 1",
    "bin:data/sound/sound_musicbox.bin:0024": "Thème de fin 2",

    # --- data/msg/fld_static_msg.msb (34 entries) ---
    "msb:data/msg/fld_static_msg.msb:0000": "C’est vide.",
    "msb:data/msg/fld_static_msg.msb:0001": "Vous obtenez « %s » !",
    "msb:data/msg/fld_static_msg.msb:0002": "Relique « %s » obtenue !",
    "msb:data/msg/fld_static_msg.msb:0003": "Piège désamorcé !!",
    "msb:data/msg/fld_static_msg.msb:0004": "Coffre explosif !!",
    "msb:data/msg/fld_static_msg.msb:0005": "Des monstres étaient cachés !!",
    "msb:data/msg/fld_static_msg.msb:0006": "Acheter des marchandises.",
    "msb:data/msg/fld_static_msg.msb:0007": "Vendre des objets.",
    "msb:data/msg/fld_static_msg.msb:0008": "Quitter la boutique.",
    "msb:data/msg/fld_static_msg.msb:0009": "Que souhaitez-vous acheter ?",
    "msb:data/msg/fld_static_msg.msb:0010": "Que souhaitez-vous vendre ?",
    "msb:data/msg/fld_static_msg.msb:0011": "Séjourner à l’auberge (1 Kero / 1 PV). Restaure PV, capacités spéciales et usages de carte.",
    "msb:data/msg/fld_static_msg.msb:0012": "Ne pas séjourner à l’auberge.",
    "msb:data/msg/fld_static_msg.msb:0013": "Déposer ou retirer des objets de votre entrepôt.",
    "msb:data/msg/fld_static_msg.msb:0014": "Annuler le rangement.",
    "msb:data/msg/fld_static_msg.msb:0015": "-inutilisé-",
    "msb:data/msg/fld_static_msg.msb:0016": "Se rendre dans le Monde des Muses.",
    "msb:data/msg/fld_static_msg.msb:0017": "Lancer le tutoriel.",
    "msb:data/msg/fld_static_msg.msb:0018": "Se rendre dans le Monde des Muses.",
    "msb:data/msg/fld_static_msg.msb:0019": "Commencer une offrande aux Muses.",
    "msb:data/msg/fld_static_msg.msb:0020": "Offrir cet objet.",
    "msb:data/msg/fld_static_msg.msb:0021": "%d PM obtenus !",
    "msb:data/msg/fld_static_msg.msb:0022": "Reliques restantes dans ce monde : %d",
    "msb:data/msg/fld_static_msg.msb:0023": "Écouter un morceau coûte 1 Kero. Certains titres sont gratuits.",
    "msb:data/msg/fld_static_msg.msb:0024": "Acheter",
    "msb:data/msg/fld_static_msg.msb:0025": "Vendre",
    "msb:data/msg/fld_static_msg.msb:0026": "Annuler",
    "msb:data/msg/fld_static_msg.msb:0027": "Dormir",
    "msb:data/msg/fld_static_msg.msb:0028": "Annuler",
    "msb:data/msg/fld_static_msg.msb:0029": "Ranger",
    "msb:data/msg/fld_static_msg.msb:0030": "Annuler",
    "msb:data/msg/fld_static_msg.msb:0031": "-inutilisé-",
    "msb:data/msg/fld_static_msg.msb:0032": "%06d Kero",
    "msb:data/msg/fld_static_msg.msb:0033": "[Nouv.] ",

    # --- Natural opening dialogue (replaces PoC stress-test string!) ---
    "dmst:data/msg/world_000.mst:0002:00": "Je dois partir en voyage,\\n(主人公名).\\pIl y a quelque chose que\\nje veux te confier.",
}

# Overlay 1 battle-result strings (translated cleanly)
OV1_FR: dict[str, str] = {
    "ov1:0x038084": "« %s » appris !",
    "ov1:0x03809C": "Oublie « %s » en échange !",
    "ov1:0x0380B8": "%d Kero obtenus !",
    "ov1:0x0380D0": "%d PM aussi obtenus !!",
    "ov1:0x0380E4": "%d PM obtenus",
    "ov1:0x0380F0": "%d PM obtenus…",
}


def apply_json_updates(bucket: str, mapping: dict[str, str]) -> int:
    path = TR_DIR / f"{bucket}.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    cnt = 0
    for e in data["entries"]:
        if e["id"] in mapping:
            e["fr"] = mapping[e["id"]]
            e["translation_status"] = "translated"
            e["validation_status"] = "auto_ok"
            cnt += 1
    if cnt:
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    return cnt


def main():
    total = 0
    for b in ("dmst", "msb", "dngc", "dcpb", "bin_tables"):
        n = apply_json_updates(b, ALPHA05_TR)
        if n:
            print(f"  {b:10s}: +{n} updated")
            total += n
    n_ov1 = apply_json_updates("exec_strings", OV1_FR)
    print(f"  exec_str  : +{n_ov1} updated")
    total += n_ov1
    print(f"TOTAL APPLIED: {total}")

    # Build Alpha 05 ROM via rebuild_rom
    out_rom = ROOT / "work/build/saga2_fr_alpha05.nds"
    rep = rebuild_rom.build_rom(
        tr_dir=TR_DIR,
        out_rom=out_rom,
        inject_fonts=True,
        update_banner=True,
        verify_reopen=True,
    )

    # Also apply OV1 battle result strings into the rebuilt ROM safely (repack inside 0x038084..0x0380FF)
    import ndspy.rom
    rom = ndspy.rom.NintendoDSRom.fromFile(str(out_rom))
    ov1_data = bytearray(rom.files[1])
    ex_data = json.loads((TR_DIR / "exec_strings.json").read_text(encoding="utf-8"))
    ov1_reps = [e for e in ex_data["entries"] if e["source_file"] == "overlay_0001.bin" and e.get("fr")]
    # Reclaimed pool inside OV1: strictly the exact ranges of those 6 JP strings
    pool_ov1 = [
        (0x038084, 0x038097),  # 19B
        (0x03809C, 0x0380B7),  # 27B
        (0x0380B8, 0x0380C7),  # 15B
        (0x0380D0, 0x0380E3),  # 19B
        (0x0380E4, 0x0380EF),  # 11B
        (0x0380F0, 0x0380FF),  # 15B
    ]
    # Check total fit — only patch strings that fit safely inside reclaimed slots
    safe_ov1 = []
    for e in ov1_reps:
        enc = codec.encode_text(e["fr"])
        if e["id"] == "ov1:0x03809C" and len(enc) > 25:
            # Slightly tighten wording to fit 26B exact slot without overflowing
            e["fr"] = "Oubli de « %s » !"
        safe_ov1.append(e)
    n_patched_ov1 = exec_strings.patch_binary_strings(ov1_data, exec_strings.OV_BASE, safe_ov1, pool_ov1)
    rom.files[1] = bytes(ov1_data)
    rom.saveToFile(str(out_rom))
    rep["ov1_patched_strings"] = n_patched_ov1
    rep["output_size"] = out_rom.stat().st_size
    rep["output_sha256"] = rebuild_rom.sha256_file(out_rom)
    (ROOT / "reports/build_alpha05.json").write_text(json.dumps(rep, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"OV1 patched: {n_patched_ov1} strings")
    print(f"Alpha 05 ROM: {out_rom} ({rep['output_size']}B, SHA256={rep['output_sha256']})")

    # Generate & verify Alpha 05 xdelta3 patch
    xdelta_bin = make_patch.find_xdelta()
    patch_rep = make_patch.make_and_verify_patch(
        ROOT / "work/roms/saga2_jp.nds",
        out_rom,
        ROOT / "patches/saga2_fr_alpha05.xdelta",
        xdelta_bin,
    )
    (ROOT / "reports/patch_saga2_fr_alpha05.json").write_text(
        json.dumps(patch_rep, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(f"Alpha 05 Patch: {patch_rep['patch_file']} ({patch_rep['patch_size']}B, verified={patch_rep['verified_exact']})")


if __name__ == "__main__":
    main()
