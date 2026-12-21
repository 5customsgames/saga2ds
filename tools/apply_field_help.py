"""Translate 100% of field_help.bin (818 entries / 330 unique location names) consistently."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import ndspy.rom

sys.path.insert(0, str(Path(__file__).resolve().parent))
import codec
import exec_strings
import make_patch
import patch_ov4_keyboard
import rebuild_rom

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
TR_DIR = ROOT / "translations"

# Ordered exact/component dictionary (longest patterns first)
TOKENS = [
    ("第１世界  ", "Monde 1 - "), ("第１世界", "Monde 1"),
    ("第２世界  ", "Monde 2 - "), ("第２世界", "Monde 2"),
    ("第３世界  ", "Monde 3 - "), ("第３世界", "Monde 3"),
    ("第４世界  ", "Monde 4 - "), ("第４世界", "Monde 4"),
    ("第５世界  ", "Monde 5 - "), ("第５世界", "Monde 5"),
    ("第６世界  ", "Monde 6 - "), ("第６世界\\n", "Monde 6 - "), ("第６世界", "Monde 6"),
    ("第７世界  ", "Monde 7 - "), ("第７世界", "Monde 7"),
    ("第８世界  ", "Monde 8 - "), ("第８世界", "Monde 8"),
    ("第９世界  ", "Monde 9 - "), ("第９世界", "Monde 9"),
    ("小世界  ", "Petit monde - "), ("小世界", "Petit monde"),
    ("アシュラの基地周辺", "Environs de la Base d’Ashura"),
    ("アシュラの基地", "Base d’Ashura"),
    ("アシュラの塔周辺", "Environs de la Tour d’Ashura"),
    ("アシュラの塔", "Tour d’Ashura"),
    ("アシュラの町", "Ville d’Ashura"),
    ("アポロンの神殿周辺", "Environs du Temple d’Apollon"),
    ("アポロンの神殿", "Temple d’Apollon"),
    ("アポロンの館", "Manoir d’Apollon"),
    ("アレイトの園", "Jardin d’Érato"),
    ("アントニーの村周辺", "Environs du Village d’Antony"),
    ("アントニーの村", "Village d’Antony"),
    ("イシスの神殿周辺", "Environs du Temple d’Isis"),
    ("イシスの神殿", "Temple d’Isis"),
    ("ウラニアの園", "Jardin d’Urania"),
    ("エウテルの園", "Jardin d’Eutère"),
    ("カイの体内", "Corps de Kai"),
    ("カリオペの園", "Jardin de Calliope"),
    ("ガーディアンの基地", "Base des Gardiens"),
    ("ガーディアンの町周辺", "Environs de la Ville des Gardiens"),
    ("ガーディアンの町", "Ville des Gardiens"),
    ("タレイアの園", "Jardin de Thalie"),
    ("デバッグフィールド１", "Terrain de débogage 1"),
    ("デバッグフィールド２", "Terrain de débogage 2"),
    ("バルハラ宮殿東殿周辺", "Environs du Palais du Valhalla (Est)"),
    ("バルハラ宮殿西殿周辺", "Environs du Palais du Valhalla (Ouest)"),
    ("バルハラ宮殿", "Palais du Valhalla"),
    ("ビーナスの大都会周辺", "Environs de la Mégalopole de Vénus"),
    ("ビーナスの大都会", "Mégalopole de Vénus"),
    ("ビーナス宮殿", "Palais de Vénus"),
    ("ポリニア・メルメネの園", "Jardin de Polynia et Melmène"),
    ("ミューズの園", "Jardins des Muses"),
    ("リンの家", "Maison de Lin"),
    ("リンの町", "Ville de Lin"),
    ("レイオーの園", "Jardin de Lio"),
    ("レプシラの園", "Jardin de Repsira"),
    ("レースの町周辺", "Environs de la Ville de la Course"),
    ("レースの町", "Ville de la Course"),
    ("エンディング用フィールド", "Terrain de fin"),
    ("古き神々の遺跡", "Ruines des Dieux anciens"),
    ("回復用の町周辺", "Environs de la Ville de repos"),
    ("回復用の町", "Ville de repos"),
    ("巨人の町周辺", "Environs de la Ville des Géants"),
    ("巨人の町", "Ville des Géants"),
    ("巨人の遺跡周辺", "Environs des Ruines des Géants"),
    ("巨人の遺跡", "Ruines des Géants"),
    ("忍者のアジト周辺", "Environs du Repaire ninja"),
    ("意地悪なダンジョン周辺", "Environs du Donjon perfide"),
    ("意地悪なダンジョン", "Donjon perfide"),
    ("故郷の町周辺", "Environs du Village natal"),
    ("故郷の町", "Village natal"),
    ("旅立ちの町", "Ville du Départ"),
    ("日本橋周辺", "Environs de Nihonbashi"),
    ("日本橋", "Nihonbashi"),
    ("最後のダンジョン", "Donjon final"),
    ("最後の町周辺", "Environs de la Ville finale"),
    ("最後の町", "Ville finale"),
    ("江戸城周辺", "Environs du Château d’Edo"),
    ("江戸城", "Château d’Edo"),
    ("海底火山周辺", "Environs du Volcan sous-marin"),
    ("海底火山", "Volcan sous-marin"),
    ("光の洞窟周辺", "Environs de la Caverne de lumière"),
    ("光の洞窟", "Caverne de lumière"),
    ("北の町周辺", "Environs de la Ville du Nord"),
    ("北の町", "Ville du Nord"),
    ("北の洞窟", "Grotte du Nord"),
    ("山の洞窟周辺", "Environs de la Caverne montagneuse"),
    ("山の洞窟", "Caverne montagneuse"),
    ("砂漠の町周辺", "Environs de la Ville du Désert"),
    ("砂漠の町", "Ville du Désert"),
    ("天の柱周辺", "Environs du Pilier céleste"),
    ("天の柱", "Pilier céleste"),
    ("越後屋の船", "Navire d’Echigoya"),
    ("越後屋", "Echigoya"),
    ("運命の城", "Château du Destin"),
    ("魂の暗域", "Zone Obscure des Âmes"),
    ("亡者の闘技場", "Arène des Morts"),
    ("中央神殿", "Temple central"),
    ("双子の園", "Jardin des Jumeaux"),
    ("城下町", "Jokamachi"),
    ("下水道連絡口", "Accès égouts"), ("連絡通路", "Passage"),
    ("下水道", "Égouts"),
    ("南の森", "Forêt du sud"),
    ("最下層", "Niveau inférieur"),
    ("港町", "Port"),
    ("火山", "Volcan"),
    ("競技場", "Arène"),
    ("船着場", "Embarcadère"),
    ("奉行所", "Tribunal du magistrat"),
    ("非常階段", "Escalier de secours"),
    ("天界", "Monde céleste"),
    # Sub-areas & rooms
    ("武器屋１号店", "Armurerie n°1"), ("武器屋２号店", "Armurerie n°2"),
    ("道具屋１号店", "Boutique n°1"), ("道具屋２号店", "Boutique n°2"),
    ("グッズ屋", "Boutique des Géants"), ("店長の部屋", "Bureau du gérant"),
    ("武器屋周辺", "Environs armurerie"), ("道具屋周辺", "Environs boutique"),
    ("宿屋周辺", "Environs auberge"),
    ("武器屋", "Armurerie"), ("道具屋", "Boutique"), ("宿屋", "Auberge"),
    ("ＰＵＢ", "Taverne"), ("きゅう舎", "Écuries"),
    ("お玉の家", "Maison d’Otama"), ("友達の家", "Maison d’ami"),
    ("寺子屋", "École"), ("学校", "École"), ("民家", "Maison"),
    ("生家", "Maison natale"), ("両親の部屋", "Chambre des parents"),
    ("自分の部屋", "Ma chambre"), ("居間", "Salon"),
    ("将軍の居室", "Salle du Shogun"), ("用心棒の部屋", "Salle des gardes"),
    ("かくし階段", "Escalier secret"), ("主の部屋", "Salle du maître"),
    ("売り場", "Boutique"), ("廊下", "Couloir"),
    ("下船倉", "Cale inférieure"), ("中船倉", "Cale centrale"), ("甲板", "Pont"),
    ("連絡通路", "Passage"),
    ("東殿", "Aile est"), ("西殿", "Aile ouest"),
    ("裏庭", "Arrière-cour"), ("外郭", "Remparts"), ("屋根", "Toit"), ("庭", "Jardin"),
    ("奥間", "Salle intérieure"), ("客間", "Salon"), ("広間", "Grand hall"),
    ("式場", "Salle de cérémonie"), ("廃墟", "Ruines"), ("内部", "Intérieur"),
    ("小部屋", "Petite salle"), ("倉庫", "Entrepôt"), ("闘技場", "Arène"),
    ("上半身", "Haut du corps"), ("下半身", "Bas du corps"),
    ("右手", "Main droite"), ("左手", "Main gauche"),
    ("右足", "Pied droit"), ("左足", "Pied gauche"),
    ("心臓", "Cœur"), ("胃と腸", "Estomac et intestins"),
    ("脳", "Cerveau"), ("頭部", "Tête"),
    ("階段", "Escalier"),
    # Floors & numbers
    ("地下１０階", "SS10"), ("地下１階", "SS1"), ("地下２階", "SS2"), ("地下３階", "SS3"),
    ("地下４階", "SS4"), ("地下５階", "SS5"), ("地下６階", "SS6"), ("地下７階", "SS7"),
    ("地下８階", "SS8"), ("地下９階", "SS9"),
    ("１０階", "10e"), ("１１階", "11e"), ("１階", "1er"), ("２階", "2e"), ("３階", "3e"),
    ("４階", "4e"), ("５階", "5e"), ("６階", "6e"), ("７階", "7e"), ("８階", "8e"), ("９階", "9e"),
    ("１号室", "Chambre 1"), ("２号室", "Chambre 2"), ("３号室", "Chambre 3"),
    ("４号室", "Chambre 4"), ("５号室", "Chambre 5"), ("６号室", "Chambre 6"),
    ("エリア１", "Zone 1"), ("エリア２", "Zone 2"), ("エリア３", "Zone 3"), ("エリア４", "Zone 4"),
    ("エリア５", "Zone 5"), ("エリア６", "Zone 6"), ("エリア７", "Zone 7"), ("エリア８", "Zone 8"),
]


def translate_place(ja: str) -> str:
    if ja == "※":
        return "*"
    s = ja.strip()
    # Replace full-width spaces separating parts with " - "
    parts = [p.strip() for p in s.replace("\u3000", "|").split("|") if p.strip()]
    out_parts = []
    for part in parts:
        res = part
        for jp, fr in TOKENS:
            res = res.replace(jp, fr)
        out_parts.append(res.strip())
    final = " - ".join(out_parts)
    # Clean any double separators
    final = final.replace(" - - ", " - ").replace("-  -", "-")
    return final


def main():
    p = TR_DIR / "dngc.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    cnt = 0
    leftover_jp = []
    for e in d["entries"]:
        if "field_help.bin" not in e["source_file"] or not e["ja"]:
            continue
        fr = translate_place(e["ja"])
        # Verify zero Japanese/full-width chars remain!
        if any((0x3000 <= ord(c) <= 0x9FFF) or (0xFF00 <= ord(c) <= 0xFFEF) for c in fr):
            leftover_jp.append((e["ja"], fr))
        e["fr"] = fr
        e["translation_status"] = "translated"
        e["validation_status"] = "auto_ok"
        cnt += 1
    if leftover_jp:
        print("LEFTOVER JP FOUND:")
        for j, f in leftover_jp[:20]:
            print(f"  {j!r} -> {f!r}")
        raise SystemExit(1)
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"field_help.bin translated: {cnt} / {cnt} (0 leftover JP!)")

    out_rom = ROOT / "work/build/saga2_fr_alpha08_field.nds"
    rep = rebuild_rom.build_rom(tr_dir=TR_DIR, out_rom=out_rom, inject_fonts=True, update_banner=True, verify_reopen=True)
    rom = ndspy.rom.NintendoDSRom.fromFile(str(out_rom))
    ex_data = json.loads((TR_DIR / "exec_strings.json").read_text(encoding="utf-8"))
    ov1_data = bytearray(rom.files[1])
    ov1_reps = [e for e in ex_data["entries"] if e["source_file"] == "overlay_0001.bin" and e.get("fr")]
    pool_ov1 = [
        (0x038084, 0x038097), (0x03809C, 0x0380B7), (0x0380B8, 0x0380C7),
        (0x0380D0, 0x0380E3), (0x0380E4, 0x0380EF), (0x0380F0, 0x0380FF),
    ]
    for e in ov1_reps:
        if e["id"] == "ov1:0x03809C" and len(codec.encode_text(e["fr"])) > 25:
            e["fr"] = "Oubli de « %s » !"
    n_ov1 = exec_strings.patch_binary_strings(ov1_data, exec_strings.OV_BASE, ov1_reps, pool_ov1)
    rom.files[1] = bytes(ov1_data)
    a9_data = bytearray(rom.arm9)
    a9_reps = [e for e in ex_data["entries"] if e["source_file"] == "arm9.bin" and e.get("fr")]
    pool_a9 = [
        (0x100F78, 0x100FB8), (0x101BF8, 0x101C34), (0x101C58, 0x101CE8), (0x103B08, 0x103C7E),
    ]
    n_a9 = exec_strings.patch_binary_strings(a9_data, exec_strings.A9_BASE, a9_reps, pool_a9)
    rom.arm9 = bytes(a9_data)
    rom.files[4] = patch_ov4_keyboard.patch_ov4_keyboard(rom.files[4])
    rom.saveToFile(str(out_rom))

    rep["ov1_patched_strings"] = n_ov1
    rep["arm9_patched_strings"] = n_a9
    rep["ov4_latin_keyboard"] = True
    rep["output_size"] = out_rom.stat().st_size
    rep["output_sha256"] = rebuild_rom.sha256_file(out_rom)
    (ROOT / "reports/build_alpha08_field.json").write_text(json.dumps(rep, indent=2, ensure_ascii=False), encoding="utf-8")
    patch_rep = make_patch.make_and_verify_patch(
        ROOT / "work/roms/saga2_jp.nds", out_rom, ROOT / "patches/saga2_fr_alpha08_field.xdelta", make_patch.find_xdelta()
    )
    (ROOT / "reports/patch_saga2_fr_alpha08_field.json").write_text(json.dumps(patch_rep, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"ROM: {out_rom} ({rep['output_size']}B, SHA256={rep['output_sha256']})")
    print(f"Replaced files: {rep['replaced_files_count']} | Replaced structured strings: {rep['replaced_strings_count']}")
    print(f"PATCH: {patch_rep['patch_file']} ({patch_rep['patch_size']}B, verified={patch_rep['verified_exact']})")


if __name__ == "__main__":
    main()
