"""Apply Alpha 06 (lot 3): tutorial_sub_msg.bin (72/72) + mark non-text DCPB entries skipped."""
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

_TUT_MSG = [
    ("Les traits des Humains",
     "Les Humains ?\\pLeurs statistiques progressent selon\\nles armes et objets utilisés.\\pSans pouvoir particulier, ils peuvent\\nmaîtriser toutes les armes."),
    ("La maîtrise des armes",
     "Chaque arme appartient à une catégorie.\\pEn utilisant souvent le même type,\\nvotre maîtrise augmente peu à peu.\\pPlus elle est élevée, plus vos dégâts\\net votre précision grimpent.\\pVous pouvez consulter ces types\\ndans le menu d’aide."),
    ("Les traits des Éspers",
     "Les Éspers ?\\pComme les Humains, ils progressent\\nselon l’équipement utilisé,\\pmais un peu plus lentement.\\pEn échange, ils apprennent des\\ncapacités spéciales par mutation !"),
    ("Les capacités spéciales",
     "Un Ésper peut mémoriser jusqu’à\\n4 capacités spéciales.\\pS’il n’a plus de place, la dernière\\nliste est oubliée pour la nouvelle.\\pPlacez celles à garder en haut !\\pUne nuit à l’auberge restaure\\ntoutes leurs utilisations.\\pTrois classes existent : Attaque,\\nDéfense et Soutien.\\pElles évoluent selon vos actions\\net influencent vos mutations."),
    ("Les traits des Monstres",
     "Les Monstres ?\\pIls se transforment en mangeant la\\nviande des ennemis vaincus.\\pLeurs stats ne montent pas au combat :\\ntout dépend de la forme choisie !"),
    ("Manger de la viande",
     "La transformation obéit à des règles\\nprécises selon votre race actuelle\\net le type de viande consommée.\\pConsultez le Guide Viande du menu\\npour prévoir vos évolutions.\\pBonne nouvelle : le Guide Viande\\nest conservé en nouvelle partie !"),
    ("Les traits des Robots",
     "Les Robots ?\\pLeurs capacités dépendent uniquement\\nde l’équipement installé.\\pÉquipez les objets aux bonus élevés\\npour renforcer la stat souhaitée !"),
    ("L’équipement des Robots",
     "Contrairement aux Humains et Éspers,\\nles Robots peuvent équiper plusieurs\\nobjets identiques.\\pUne nuit à l’auberge recharge\\nleurs utilisations à bloc.\\pAttention : équiper ou retirer un\\nobjet divise ses charges par deux !\\pSeules les techniques échappent\\nà cette règle.\\pEnfin, les Robots excellent\\navec les armes à feu."),
    ("Qui sont les Déesses du Destin ?",
     "Ce sont les trois sœurs qui\\ngouvernent le destin : les Moires.\\pChacune a un rôle précis :\\nattribuer, renforcer ou couper\\nles Fils du Destin."),
    ("Où les rencontrer ?",
     "Au Château du Destin, bien sûr !\\pOn raconte qu’un guide attend\\ndans les Jardins des Muses.\\pAllez lui parler !"),
    ("Qui est Lachésis ?",
     "Lachésis est la déesse qui attribue\\nles Fils du Destin.\\pMais elle demande des points\\nspéciaux en échange…"),
    ("Qui est Clotho ?",
     "Clotho est la déesse qui renforce\\nles Fils du Destin.\\pElle réclame un objet spécial\\nen échange…"),
    ("Qui est Atropos ?",
     "Atropos tranche les liens\\net réinitialise votre titre d’équipe.\\pRéfléchissez bien avant d’accepter :\\nc’est irréversible !\\pElle permet aussi de refuser\\nl’aide des Muses."),
    ("Les Fils du Destin",
     "Il existe 8 sortes de Fils du Destin.\\pEn posséder un seul débloque\\nles Chaînes en combat.\\pChaque fil modifie vos relations\\net détermine le titre d’équipe."),
    ("Qui sont les Muses ?",
     "Des déesses proches des humains.\\pSi votre style de combat leur plaît,\\nelles vous offrent des PM.\\pSi vous vous liez d’amitié,\\nelles peuvent même vous aider\\nen plein combat !"),
    ("Où rencontrer les Muses ?",
     "Seul le guide peut vous mener\\nau Monde des Muses.\\pIl est peut-être plus proche\\nque vous ne le pensez…"),
    ("L’évaluation de Calliope", "Vaincre vos ennemis le plus vite possible."),
    ("L’évaluation de Polynia", "Infliger des dégâts colossaux."),
    ("L’évaluation de Melmène", "Combattre en encaissant peu de dégâts."),
    ("L’évaluation d’Eutère", "Varier vos actions en combat."),
    ("L’évaluation de Thalie", "Exploiter les faiblesses et bloquer l’ennemi."),
    ("L’évaluation de Repsira", "Utiliser Force/Agilité ou vaincre malgré un allié K.O."),
    ("L’évaluation de Lio", "Soigner vos compagnons blessés."),
    ("L’évaluation d’Érato", "Utiliser des capacités liées à la magie."),
    ("L’évaluation d’Urania", "Réaliser des attaques en Chaîne efficaces."),
    ("Que sont les Chaînes ?",
     "Lorsque vous possédez des Fils,\\nun bouton Chaîne apparaît en combat.\\pAppuyez dessus pour lancer une\\nattaque combinée surpuissante !\\pPortée et dégâts augmentent fortement."),
    ("Les rencontres en chaîne",
     "Si plusieurs ennemis rôdent autour\\nde vous, ils peuvent rejoindre le\\nmême combat en chaîne !\\pSoyez prudents dans les zones denses."),
    ("L’évaluation de combat",
     "Les Muses observent votre style\\nde combat en secret.\\pSi vous répondez à leurs critères,\\nelles offrent des PM en récompense."),
    ("Que sont les Reliques ?",
     "Des trésors laissés par les\\nDieux anciens.\\pEn porter une octroie des aptitudes\\nde carte et améliore la mini-carte,\\net booste vos statistiques !"),
    ("Les aptitudes de carte",
     "Certaines aptitudes doivent être\\néquipées pour s’activer en exploration ;\\nd’autres sont purement passives.\\pQuand le panneau « Ability » s’affiche,\\nvous pouvez utiliser votre aptitude."),
    ("Les trésors enfouis",
     "Équipez Excavation et approchez\\nd’un point suspect !\\pQuand le panneau s’affiche en haut,\\ncreusez pour découvrir des trésors\\nou des cadeaux pour les Muses."),
    ("Où les trouver ?",
     "Ils sont enfouis partout dans\\nles mondes.\\pAvec le bon radar sur la mini-carte,\\nrepassez explorer les anciens lieux !"),
    ("L’entrepôt",
     "Un petit gluant gourmand dans\\nl’auberge garde gratuitement les\\nobjets que vous ne portez pas."),
    ("L’Arène des Morts",
     "Vous pouvez y affronter les âmes\\ndes ennemis vaincus avec des amis.\\pAttention : ils sont bien plus forts\\nque la première fois !"),
    ("La Zone Obscure des Âmes",
     "Vous avez gagné le droit d’y entrer.\\pJe n’ai aucun conseil à donner :\\nallez découvrir par vous-même !"),
    ("????????", "????????"),
]


def main():
    # 1. Tutorial sub msg (72/72)
    p = TR_DIR / "dngc.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    mapping = {}
    for i, (t, m) in enumerate(_TUT_MSG):
        mapping[f"dngc:data/event/tutorial_sub_msg.bin:{i:04d}:0"] = t
        mapping[f"dngc:data/event/tutorial_sub_msg.bin:{i:04d}:1"] = m
    cnt = 0
    for e in d["entries"]:
        if e["id"] in mapping:
            e["fr"] = mapping[e["id"]]
            e["translation_status"] = "translated"
            e["validation_status"] = "auto_ok"
            cnt += 1
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False), encoding="utf-8")

    # 2. Mark non-text / identical-to-EN DCPB entries as skipped (safety guard!)
    pd = TR_DIR / "dcpb.json"
    dd = json.loads(pd.read_text(encoding="utf-8"))
    skipped = 0
    for e in dd["entries"]:
        if e["ja"] == e["en"] and e.get("translation_status") == "untranslated":
            e["translation_status"] = "skipped"
            e["validation_status"] = "auto_ok"
            skipped += 1
    pd.write_text(json.dumps(dd, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Alpha 06 lot 3: tutorial_sub_msg +{cnt} | DCPB non-text marked skipped: {skipped}")

    # 3. Rebuild + verify + patch
    out_rom = ROOT / "work/build/saga2_fr_alpha06_lot3.nds"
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
    (ROOT / "reports/build_alpha06_lot3.json").write_text(json.dumps(rep, indent=2, ensure_ascii=False), encoding="utf-8")

    patch_rep = make_patch.make_and_verify_patch(
        ROOT / "work/roms/saga2_jp.nds", out_rom, ROOT / "patches/saga2_fr_alpha06_lot3.xdelta", make_patch.find_xdelta()
    )
    (ROOT / "reports/patch_saga2_fr_alpha06_lot3.json").write_text(json.dumps(patch_rep, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"ROM: {out_rom} ({rep['output_size']}B, SHA256={rep['output_sha256']})")
    print(f"PATCH: {patch_rep['patch_file']} ({patch_rep['patch_size']}B, verified={patch_rep['verified_exact']})")


if __name__ == "__main__":
    main()
