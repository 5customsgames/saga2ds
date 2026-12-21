"""Apply Alpha 06 (lot 2): memo_message.bin (294 entries complete)."""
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

_MEMO_ROWS = [
    ("Reliques", "Héritage des Dieux anciens."),
    ("Reliques", "En réunir 77 forme une statue de Déesse."),
    ("Reliques", "Chacune renferme un pouvoir différent."),
    ("Reliques", "Le Miroir des Esprits révèle le nombre\\nde Reliques dans le monde actuel."),
    ("Reliques", "Les Ailes d’Ange téléportent vers\\nles lieux déjà visités."),
    ("Reliques", "Abuser du pouvoir des Reliques\\ndéstabilise l’équilibre du monde."),
    ("Reliques", "Ashura n’est pas le seul être puissant\\nà convoiter les Reliques."),
    ("Reliques", "Apollon a volé les 76 Reliques\\nque nous avions réunies."),
    ("Reliques", "Les Gardiens ont menti sur la statue\\ndivisée en 77 morceaux."),
    ("Reliques", "Il existe en réalité 78 Reliques."),
    ("Reliques", "La dernière est dans le Donjon final."),
    ("Mon père", "Père cherche à protéger les Reliques."),
    ("Mon père", "Il serait passé voir Kai."),
    ("Mon père", "Retrouvé dans le Monde des Géants,\\nil doit repartir protéger les Reliques."),
    ("Mon père", "Papa était aussi le père de Lin ?!"),
    ("Mon père", "C’est un Colonel des Gardiens."),
    ("Mon père", "Un chasseur de Reliques hors pair."),
    ("Mon père", "Il a protégé un graal, une arche\\net quatre cristaux par le passé."),
    ("Mon père", "Il remplaçait simplement le vrai père\\nde Lin, porté disparu."),
    ("Mon père", "Il est mort en tentant de sauver Lin…"),
    ("Mon père", "Papa est vivant !"),
    ("Piliers célestes", "Au nord des montagnes se dresse\\nun pilier géant : un Pilier céleste."),
    ("Piliers célestes", "Les Piliers célestes soutiennent\\nle monde céleste."),
    ("Piliers célestes", "Le Pilier céleste mène au Monde d’Ashura."),
    ("Piliers célestes", "Les Piliers célestes deviennent instables.\\nLe monde risque de se disloquer."),
    ("Piliers célestes", "Le Système de défense final s’est activé."),
    ("Divers", "Il existe bien d’autres mondes\\nau-delà de celui-ci."),
    ("Monde initial", "Le reste du monde attend\\nau-delà de la Grotte du Nord."),
    ("Monde initial", "Le Temple d’Isis est à l’ouest\\nde la Ville du Départ."),
    ("Monde initial", "Une charmante prêtresse nommée Kai\\nvit au Temple d’Isis."),
    ("Monde initial", "Kai possède le pouvoir magique\\nde guérison."),
    ("Monde initial", "Des Reliques se trouvent dans les\\nRuines des Dieux anciens."),
    ("Monde initial", "Apportez une Relique dans la forêt du sud\\npour révéler l’emplacement des ruines."),
    ("Monde initial", "Les Gardiens veillaient sur les Reliques."),
    ("Monde initial", "Les sbires d’Ashura ont volé\\nles Reliques des Gardiens."),
    ("Ashura", "Un simple gobelin est devenu un monstre\\nà 3 têtes et 4 bras grâce aux Reliques."),
    ("Ashura", "Les assaillants sont les sbires\\ndu seigneur démon Ashura."),
    ("Ashura", "Ils cherchent eux aussi les Reliques."),
    ("Ashura", "Il veut conquérir tous les mondes\\net devenir le dieu unique."),
    ("Ashura", "La base d’Ashura est dans la vallée du nord."),
    ("Ashura", "Les gens ordinaires ne peuvent y entrer."),
    ("Ashura", "La base bloque l’accès au Pilier céleste."),
    ("Ashura", "Les Reliques ont déjà été envoyées\\nà Ashura."),
    ("Ashura", "Fort de ces Reliques, Ashura va\\nrevenir plus puissant que jamais."),
    ("Ashura", "Un espion s’est infiltré dans la tour,\\nmais a été capturé."),
    ("Ashura", "Un homme arrogant au fouet… papa ?"),
    ("Ashura", "La tour est cachée dans une tempête de sable."),
    ("Ashura", "À l’ouest ?"),
    ("Ashura", "À l’est ?"),
    ("Ashura", "Au sud ?"),
    ("Ashura", "Suivez les cactus depuis l’ouest de la ville :\\nla tour se trouve près du dernier."),
    ("Ashura", "La magie de Kai vient des Reliques\\nqu’elle porte en elle depuis sa naissance."),
    ("Ashura", "Ashura convoite même les Reliques\\nenfermées dans le corps de Kai."),
    ("Ashura", "Ses sbires se sont miniaturisés pour\\nentrer dans le corps de Kai."),
    ("Ashura", "Des monstres rôdent à l’intérieur de Kai."),
    ("Ashura", "Sa vie est en danger tant que\\nles Reliques ne sont pas retirées."),
    ("Ashura", "Le seul moyen d’entrer est de se miniaturiser."),
    ("Ashura", "La tribu des Géants connaît le secret\\nde la miniaturisation."),
    ("Ville des Géants", "Après le Monde du Désert s’étend\\nle Monde des Géants."),
    ("Ville des Géants", "Les Géants ont rétréci pour devenir\\ncomme des humains et ont disparu."),
    ("Ville des Géants", "Il n’y a plus aucun signe d’eux."),
    ("Ville des Géants", "Les rues de l’ancienne cité existent encore."),
    ("Ville des Géants", "Une boutique vend des objets de Géants.\\nIls sauront peut-être quelque chose."),
    ("Ville des Géants", "Johnny connaît le chemin."),
    ("Ville des Géants", "Johnny aurait jadis été un Géant."),
    ("Ville des Géants", "À l’est de la ville, une marche\\nd’escalier peut être détruite."),
    ("Ville des Géants", "Une maison de Géant abrite un trou de souris."),
    ("Monde d’Apollon", "Apollon, un dieu nouveau."),
    ("Monde d’Apollon", "« Là où le vent souffle sous la terre. »"),
    ("Monde d’Apollon", "Le Dieu de la montagne vit\\ndans la Caverne montagneuse."),
    ("Monde d’Apollon", "Les jours de grand vent, il chante\\nau fond de la caverne."),
    ("Monde d’Apollon", "Le chant du vent dans la roche."),
    ("Monde d’Apollon", "« Là où la flamme brûle sous l’eau. »"),
    ("Monde d’Apollon", "Le Dieu dragon vit au large du cap ;\\nson souffle toxique coule les navires."),
    ("Monde d’Apollon", "Parfois, la mer s’illumine de rouge."),
    ("Monde d’Apollon", "Un volcan sous-marin ?"),
    ("Monde d’Apollon", "La légende d’un homme épris d’une sirène."),
    ("Monde d’Apollon", "Il est entré dans la mer par le cap du sud."),
    ("Monde d’Apollon", "« Là où l’ombre naît de la lumière. »"),
    ("Monde d’Apollon", "Un donjon d’un blanc éblouissant."),
    ("Monde d’Apollon", "Une grotte si lumineuse qu’on y est aveuglé.\\nIl faut un œil qui voit la vérité."),
    ("Monde d’Apollon", "Lin n’est pas revenue de la caverne."),
    ("Monde d’Apollon", "Le père de Lin est porté disparu."),
    ("Gardiens", "Il existe une base secrète des Gardiens."),
    ("Gardiens", "Ils se battent pour protéger les mondes."),
    ("Gardiens", "Ils étudient les mondes et les Reliques."),
    ("Gardiens", "Des individus suspects traînent\\ntoujours à la taverne."),
    ("Gardiens", "Des gens disparaissent et réapparaissent."),
    ("Gardiens", "À chaque fois, le « Thème des héros »\\nrésonne depuis la taverne."),
    ("Gardiens", "Utilisez le juke-box !"),
    ("Gardiens", "Les espions du dieu nouveau cherchent\\nla base secrète."),
    ("Gardiens", "Les sbires du dieu nouveau ont trouvé\\nla base et attaquent."),
    ("Gardiens", "Le père de Lin était aussi un Gardien,\\nun proche ami de mon père."),
    ("Gardiens", "Lin a été enlevée !"),
    ("Monde de Vénus", "Seuls les êtres beaux peuvent vivre ici."),
    ("Monde de Vénus", "Les remparts isolent la cité\\ndu monde extérieur jugé impur."),
    ("Monde de Vénus", "Un village misérable s’étend hors des murs."),
    ("Monde de Vénus", "Les égouts recèlent encore des objets utiles."),
    ("Monde de Vénus", "L’entrée des égouts se trouve au nord\\ndes remparts."),
    ("Monde de Vénus", "Les Ruines des Dieux anciens se dressaient\\nau nord du village."),
    ("Monde de Vénus", "Un volcan a surgi à la place des ruines."),
    ("Monde de Vénus", "Antony, l’ami d’enfance d’Olivia,\\na été banni de la cité."),
    ("Monde de Vénus", "Vénus force Olivia à épouser Julius."),
    ("Monde de Vénus", "Antony a dérobé une Relique."),
    ("Monde de Vénus", "Le mariage va bientôt commencer au palais."),
    ("Course", "Un tournoi de course organisé par Apollon."),
    ("Course", "Franchir tous les obstacles permet\\nde remporter une Relique."),
    ("Course", "Les meilleurs chasseurs de Reliques\\nde tous les mondes sont réunis."),
    ("Course", "Les écuries louent des dragons de course."),
    ("Course", "Le dragon le plus rapide est aussi\\nle plus cher."),
    ("Course", "Comme la fable du lièvre et de la tortue."),
    ("Grand Edo", "Otama est une détective."),
    ("Grand Edo", "Son père a été tué en enquêtant\\nsur Echigoya."),
    ("Grand Edo", "Echigoya amasse une fortune colossale."),
    ("Grand Edo", "La contrebande circule en secret."),
    ("Grand Edo", "Des malfaiteurs viseraient la vie\\ndu Shogun."),
    ("Grand Edo", "Echigoya dirige un trafic illégal."),
    ("Grand Edo", "Si nous saisissons son navire…"),
    ("Grand Edo", "Le navire est amarré au port du sud."),
    ("Grand Edo", "Otama est entrée seule dans le navire."),
    ("Grand Edo", "Nous tenons la preuve !\\nAllons au tribunal du magistrat."),
    ("Grand Edo", "La contrebande s’est volatilisée."),
    ("Grand Edo", "Quelqu’un de très haut placé\\nprotège Echigoya."),
    ("Grand Edo", "Le cerveau est le Shogun !"),
    ("Grand Edo", "Rônin était en réalité un Gardien."),
    ("Grand Edo", "L’Ôgosho, père du Shogun,\\ncollectionnait les Reliques."),
    ("Grand Edo", "Affaire classée."),
    ("Monde final", "Personne n’est revenu vivant\\ndu Donjon final."),
    ("Monde final", "Le donjon est immense : emportez un\\nRefuge, il agit comme une auberge."),
    ("Monde final", "Le Pilier céleste de ce monde mène\\nau Temple central."),
    ("Monde final", "Une autre Relique se cache ici,\\nà l’insu même d’Apollon."),
    ("Monde final", "La dernière Relique est gardée par\\nun monstre terrifiant."),
    ("Monde final", "Le boss est immunisé à la paralysie,\\nau sommeil, au poison et à la mort."),
    ("Temple central", "Après l’activation des Reliques."),
    ("Temple central", "La puissance des Reliques peut\\npeut-être tout arranger ?"),
    ("Temple central", "Leur pouvoir est imprévisible."),
    ("Temple central", "Il faut stopper ces secousses !"),
    ("Dieux anciens", "L’un des Dieux anciens."),
    ("Dieux anciens", "Sans intervention, le monde s’effondrera."),
    ("Dieux anciens", "Il faut atteindre le centre du monde."),
    ("Dieux anciens", "Ils attendent depuis des millénaires\\nsous forme de Reliques."),
    ("Dieux anciens", "Une fois réparé, il replonge en sommeil."),
    ("Divers", "Les Dieux anciens bâtirent jadis\\nune civilisation surpuissante."),
    ("Divers", "Ils auraient péri en perdant\\nle contrôle de leur propre pouvoir."),
    ("Divers", "Les dieux nouveaux :\\nAshura, Apollon, Vénus, Odin."),
    ("Divers", "Palais du Valhalla…\\nLes guerriers tombés y reposent."),
    ("???", "Pas encore disponible."),
]


def main():
    p = TR_DIR / "dngc.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    mapping = {}
    for i, (t, desc) in enumerate(_MEMO_ROWS):
        mapping[f"dngc:data/event/memo_message.bin:{i:04d}:0"] = t
        mapping[f"dngc:data/event/memo_message.bin:{i:04d}:1"] = desc
    cnt = 0
    for e in d["entries"]:
        if e["id"] in mapping:
            e["fr"] = mapping[e["id"]]
            e["translation_status"] = "translated"
            e["validation_status"] = "auto_ok"
            cnt += 1
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Alpha 06 lot 2 applied: dngc +{cnt}")

    out_rom = ROOT / "work/build/saga2_fr_alpha06_lot2.nds"
    rep = rebuild_rom.build_rom(
        tr_dir=TR_DIR,
        out_rom=out_rom,
        inject_fonts=True,
        update_banner=True,
        verify_reopen=True,
    )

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
    (ROOT / "reports/build_alpha06_lot2.json").write_text(json.dumps(rep, indent=2, ensure_ascii=False), encoding="utf-8")

    xdelta_bin = make_patch.find_xdelta()
    patch_rep = make_patch.make_and_verify_patch(
        ROOT / "work/roms/saga2_jp.nds",
        out_rom,
        ROOT / "patches/saga2_fr_alpha06_lot2.xdelta",
        xdelta_bin,
    )
    (ROOT / "reports/patch_saga2_fr_alpha06_lot2.json").write_text(
        json.dumps(patch_rep, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(f"ROM: {out_rom} ({rep['output_size']}B, SHA256={rep['output_sha256']})")
    print(f"Replaced files: {rep['replaced_files_count']} | Replaced structured strings: {rep['replaced_strings_count']}")
    print(f"PATCH: {patch_rep['patch_file']} ({patch_rep['patch_size']}B, verified={patch_rep['verified_exact']})")


if __name__ == "__main__":
    main()
