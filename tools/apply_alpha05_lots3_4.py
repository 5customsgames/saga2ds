"""Apply Lots 3 & 4 French translations (meatdic_race, charamake, titles, map_ability, moirai, unique_help)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
TR_DIR = ROOT / "translations"

LOT3_BIN: dict[str, str] = {
    "bin:data/chara/meatdic_race.bin:0000": "Démon",
    "bin:data/chara/meatdic_race.bin:0001": "Rocher",
    "bin:data/chara/meatdic_race.bin:0002": "Cheval",
    "bin:data/chara/meatdic_race.bin:0003": "Loup-garou",
    "bin:data/chara/meatdic_race.bin:0004": "Oni",
    "bin:data/chara/meatdic_race.bin:0005": "Squelette",
    "bin:data/chara/meatdic_race.bin:0006": "Grenouille",
    "bin:data/chara/meatdic_race.bin:0007": "Crabe",
    "bin:data/chara/meatdic_race.bin:0008": "Tortue",
    "bin:data/chara/meatdic_race.bin:0009": "Arbre",
    "bin:data/chara/meatdic_race.bin:0010": "Champignon",
    "bin:data/chara/meatdic_race.bin:0011": "Chimère",
    "bin:data/chara/meatdic_race.bin:0012": "Dinosaure",
    "bin:data/chara/meatdic_race.bin:0013": "Araignée",
    "bin:data/chara/meatdic_race.bin:0014": "Épée",
    "bin:data/chara/meatdic_race.bin:0015": "Scarabée",
    "bin:data/chara/meatdic_race.bin:0016": "Golem",
    "bin:data/chara/meatdic_race.bin:0017": "Insectoïde",
    "bin:data/chara/meatdic_race.bin:0018": "Poisson",
    "bin:data/chara/meatdic_race.bin:0019": "Gluant",
    "bin:data/chara/meatdic_race.bin:0020": "Zombie",
    "bin:data/chara/meatdic_race.bin:0021": "Pieuvre",
    "bin:data/chara/meatdic_race.bin:0022": "Papillon",
    "bin:data/chara/meatdic_race.bin:0023": "Lézard",
    "bin:data/chara/meatdic_race.bin:0024": "Tigre",
    "bin:data/chara/meatdic_race.bin:0025": "Dragon",
    "bin:data/chara/meatdic_race.bin:0026": "Oiseau",
    "bin:data/chara/meatdic_race.bin:0027": "Homme-oiseau",
    "bin:data/chara/meatdic_race.bin:0028": "Fleur",
    "bin:data/chara/meatdic_race.bin:0029": "Serpent",
    "bin:data/chara/meatdic_race.bin:0030": "Naga",
    "bin:data/chara/meatdic_race.bin:0031": "Ver",
    "bin:data/chara/meatdic_race.bin:0032": "Œil",
    "bin:data/chara/meatdic_race.bin:0033": "Fantôme",
    "bin:data/chara/meatdic_race.bin:0034": "Fée",
    "bin:data/chara/meatdic_race.bin:0035": "Ptérosaure",
    "bin:data/chara/meatdic_race.bin:0036": "Virus",
    "bin:data/chara/meatdic_race.bin:0037": "Amibe",
    "bin:data/chara/meatdic_race.bin:0038": "Boss",
    "bin:data/chara/meatdic_race.bin:0039": "Humain",
    "bin:data/chara/meatdic_race.bin:0040": "Ésper",
    "bin:data/chara/meatdic_race.bin:0041": "Méca",
    "bin:data/chara/meatdic_race.bin:0042": "Dieu",
    "bin:data/chara/meatdic_race.bin:0043": "Muse",
}

LOT3_4_DNGC: dict[str, str] = {}

# charamake_chara_help (20 model types + 3 starter monsters)
for i in range(20):
    num = (i % 4) + 1
    LOT3_4_DNGC[f"dngc:data/chara/charamake_chara_help.bin:{i:04d}:0"] = f"Modèle {num}"
    LOT3_4_DNGC[f"dngc:data/chara/charamake_chara_help.bin:{i:04d}:1"] = "Choisissez l’apparence du personnage."
LOT3_4_DNGC.update({
    "dngc:data/chara/charamake_chara_help.bin:0020:0": "Familier",
    "dngc:data/chara/charamake_chara_help.bin:0020:1": "Monstre doué pour endormir ses ennemis.",
    "dngc:data/chara/charamake_chara_help.bin:0021:0": "Gluant",
    "dngc:data/chara/charamake_chara_help.bin:0021:1": "Monstre doué pour absorber les PV ennemis.",
    "dngc:data/chara/charamake_chara_help.bin:0022:0": "Mini-dragon",
    "dngc:data/chara/charamake_chara_help.bin:0022:1": "Monstre doué pour les attaques de feu globales.",
    # charamake_group_help
    "dngc:data/chara/charamake_group_help.bin:0000:0": "Humain (H)",
    "dngc:data/chara/charamake_group_help.bin:0000:1": "Race spécialisée dans le maniement des armes.",
    "dngc:data/chara/charamake_group_help.bin:0001:0": "Humaine (F)",
    "dngc:data/chara/charamake_group_help.bin:0001:1": "Race spécialisée dans le maniement des armes.",
    "dngc:data/chara/charamake_group_help.bin:0002:0": "Ésper (H)",
    "dngc:data/chara/charamake_group_help.bin:0002:1": "Race maîtrisant des pouvoirs psychiques uniques.",
    "dngc:data/chara/charamake_group_help.bin:0003:0": "Ésper (F)",
    "dngc:data/chara/charamake_group_help.bin:0003:1": "Race maîtrisant des pouvoirs psychiques uniques.",
    "dngc:data/chara/charamake_group_help.bin:0004:0": "Méca",
    "dngc:data/chara/charamake_group_help.bin:0004:1": "Race qui se renforce grâce à son équipement.",
    "dngc:data/chara/charamake_group_help.bin:0005:0": "Monstre",
    "dngc:data/chara/charamake_group_help.bin:0005:1": "Race qui évolue en dévorant de la viande.",
})

# mainevent_title (38 entries)
_MAIN_TITLES = [
    "L’aube de la légende", "Le Départ", "Le prêtre guérisseur", "Sur les traces du père",
    "Les Reliques dérobées", "Le complot d’Ashura", "Le trésor caché", "L’héritage des Géants",
    "Dans le corps de Kai", "L’énigme d’Apollon", "La rencontre de Lin", "Le dieu de la montagne",
    "Doutes sur mon père", "Volcan sous-marin", "Caverne de lumière", "Ville des héros",
    "La ville attaquée", "L’ombre du père", "Au-delà du chagrin", "Mégalopole",
    "Le dilemme d’Antony", "Serments de mensonges", "Course de dragons", "Le détective rusé",
    "Le serment d’Otama", "Le crime étouffé", "Le mal rôde à Edo", "Grande bataille d’Edo",
    "Caprice des fées", "L’heure du serment", "Le vrai visage d’Apollon", "Le retour du père",
    "La dernière Relique", "Combat fatal", "Renaissance de la Déesse", "Le centre des mondes",
    "Légende des Reliques",
]
for i, t in enumerate(_MAIN_TITLES):
    LOT3_4_DNGC[f"dngc:data/event/mainevent_title.bin:{i:04d}:0"] = t
    LOT3_4_DNGC[f"dngc:data/event/mainevent_title.bin:{i:04d}:1"] = t
LOT3_4_DNGC["dngc:data/event/mainevent_title.bin:0037:0"] = "???"
LOT3_4_DNGC["dngc:data/event/mainevent_title.bin:0037:1"] = "Pas encore consultable"

# memo_title (16)
_MEMO = [
    ("Reliques", "Notes concernant les Reliques"),
    ("Mon père", "Notes concernant votre père"),
    ("Piliers célestes", "Notes concernant les Piliers célestes"),
    ("Monde initial", "Notes concernant le monde de départ"),
    ("Ashura", "Notes concernant Ashura"),
    ("Ville des Géants", "Notes concernant la Ville des Géants"),
    ("Monde d’Apollon", "Notes concernant le monde d’Apollon"),
    ("Gardiens", "Notes concernant les Gardiens"),
    ("Monde de Vénus", "Notes concernant le monde de Vénus"),
    ("Course", "Notes concernant la course"),
    ("Grand Edo", "Notes concernant le Grand Edo"),
    ("Monde final", "Notes concernant le monde final"),
    ("Temple central", "Notes concernant le Temple central"),
    ("Dieux anciens", "Notes concernant les Dieux anciens"),
    ("Divers", "Autres notes diverses"),
    ("???", "Pas encore consultable"),
]
for i, (t, d) in enumerate(_MEMO):
    LOT3_4_DNGC[f"dngc:data/event/memo_title.bin:{i:04d}:0"] = t
    LOT3_4_DNGC[f"dngc:data/event/memo_title.bin:{i:04d}:1"] = d

# volunteer_top_help (3)
LOT3_4_DNGC.update({
    "dngc:data/event/volunteer_top_help.bin:0000:0": "Aller au Monde des Muses",
    "dngc:data/event/volunteer_top_help.bin:0000:1": "Se rendre dans le Monde des Muses.",
    "dngc:data/event/volunteer_top_help.bin:0001:0": "Tutoriel",
    "dngc:data/event/volunteer_top_help.bin:0001:1": "Consulter les tutoriels.",
    "dngc:data/event/volunteer_top_help.bin:0002:0": "??????",
    "dngc:data/event/volunteer_top_help.bin:0002:1": "??????",
})

# Lot 4: map_ability_help & map_ability_help_up (19 each)
_MAP_AB = [
    ("Détecteur", "Indique le nombre de Reliques restantes dans le monde (infini).", "Indique le nombre de Reliques restantes."),
    ("Démolition", "Détruit les murs et piliers fissurés.", "Détruit murs et piliers fissurés."),
    ("Excavation", "Déterre des coffres aux points de trésor.", "Déterre des coffres cachés."),
    ("Désamorçage", "Désactive les pièges des coffres.", "Désactive les pièges des coffres."),
    ("Furtivité", "Permet de rester invisible aux ennemis un instant.", "Rend invisible aux ennemis un instant."),
    ("Téléportation", "Permet de revenir dans un lieu déjà visité.", "Téléporte vers un lieu déjà visité."),
    ("Énergie", "Restaure PV et statuts aux points d’énergie.", "Restaure les PV aux points d’énergie."),
    ("Bouclier magma", "Annule brièvement les dégâts du magma.", "Annule brièvement les dégâts du magma."),
    ("Course rapide", "Permet de se déplacer plus vite sur le terrain.", "Accélère les déplacements sur le terrain."),
    ("Initiative", "Augmente les chances d’agir en premier en combat.", "Permet d’attaquer en premier plus souvent."),
    ("Discipline", "Réduit les stats mais augmente les butins.", "Réduit les stats, augmente les butins."),
    ("Repères", "Affiche villes et donjons sur la mini-carte.", "Aucun"),
    ("Radar coffres", "Affiche les coffres sur la mini-carte.", "Aucun"),
    ("Radar bris", "Affiche les murs destructibles sur la mini-carte.", "Aucun"),
    ("Vue élargie", "Élargit la portée de la mini-carte en donjon.", "Aucun"),
    ("Radar trésors", "Affiche les points de trésor sur la mini-carte.", "Aucun"),
    ("Radar danger", "Affiche les ennemis sur la mini-carte.", "Aucun"),
    ("Radar énergie", "Affiche les points d’énergie sur la mini-carte.", "Aucun"),
    ("Expertise coffre", "Colore les coffres sur la mini-carte : jaune (objet), bleu (Relique), rouge (piège), gris (vide).", "Aucun"),
]
for i, (name, d1, d2) in enumerate(_MAP_AB):
    LOT3_4_DNGC[f"dngc:data/field/map_ability_help.bin:{i:04d}:0"] = name
    LOT3_4_DNGC[f"dngc:data/field/map_ability_help.bin:{i:04d}:1"] = d1
    LOT3_4_DNGC[f"dngc:data/field/map_ability_help_up.bin:{i:04d}:0"] = name
    LOT3_4_DNGC[f"dngc:data/field/map_ability_help_up.bin:{i:04d}:1"] = d2

# moirai_chain_help (8), moirai_help (9), unique_help (12 non-empty)
LOT3_4_DNGC.update({
    "dngc:data/script/moirai_chain_help.bin:0000:0": "Amour",
    "dngc:data/script/moirai_chain_help.bin:0000:1": "Aucun",
    "dngc:data/script/moirai_chain_help.bin:0001:0": "Haine",
    "dngc:data/script/moirai_chain_help.bin:0001:1": "Efficacité chaîne +100 %",
    "dngc:data/script/moirai_chain_help.bin:0002:0": "Amitié",
    "dngc:data/script/moirai_chain_help.bin:0003:0": "Conflit",
    "dngc:data/script/moirai_chain_help.bin:0004:0": "Famille",
    "dngc:data/script/moirai_chain_help.bin:0005:0": "Solitaire",
    "dngc:data/script/moirai_chain_help.bin:0006:0": "Entraide",
    "dngc:data/script/moirai_chain_help.bin:0007:0": "Rivalité",
    "dngc:data/script/moirai_help.bin:0000:0": "vide",
    "dngc:data/script/moirai_help.bin:0000:1": "vide",
    "dngc:data/script/moirai_help.bin:0001:0": "Fil d’Amour 1",
    "dngc:data/script/moirai_help.bin:0002:0": "Fil d’Amitié 1",
    "dngc:data/script/moirai_help.bin:0003:0": "Fil de Famille 1",
    "dngc:data/script/moirai_help.bin:0004:0": "Fil d’Entraide 1",
    "dngc:data/script/moirai_help.bin:0005:0": "Fil de Haine 1",
    "dngc:data/script/moirai_help.bin:0006:0": "Fil de Conflit 1",
    "dngc:data/script/moirai_help.bin:0007:0": "Fil Solitaire 1",
    "dngc:data/script/moirai_help.bin:0008:0": "Fil de Rivalité 1",
    "dngc:data/script/unique_help.bin:0001:0": "Rétrécis !",
    "dngc:data/script/unique_help.bin:0001:1": "Nécessaire pour se miniaturiser",
    "dngc:data/script/unique_help.bin:0002:0": "Clé des égouts",
    "dngc:data/script/unique_help.bin:0002:1": "Nécessaire pour les égouts du 6e monde",
    "dngc:data/script/unique_help.bin:0003:0": "Circuit logique",
    "dngc:data/script/unique_help.bin:0003:1": "Requis pour l’événement d’Eutère",
    "dngc:data/script/unique_help.bin:0004:0": "Moteur PS",
    "dngc:data/script/unique_help.bin:0004:1": "Requis pour l’événement d’Eutère",
    "dngc:data/script/unique_help.bin:0005:0": "Auto-réparation",
    "dngc:data/script/unique_help.bin:0005:1": "Requis pour l’événement d’Eutère",
    "dngc:data/script/unique_help.bin:0006:0": "Limiteur ROUGE",
    "dngc:data/script/unique_help.bin:0006:1": "Requis pour l’événement d’Eutère",
    "dngc:data/script/unique_help.bin:0007:0": "Clé du cachot",
    "dngc:data/script/unique_help.bin:0007:1": "Requis pour l’événement de Melmène",
    "dngc:data/script/unique_help.bin:0008:0": "Miel purifiant",
    "dngc:data/script/unique_help.bin:0008:1": "Requis pour l’événement de Thalie",
    "dngc:data/script/unique_help.bin:0009:0": "Gouttes de géant",
    "dngc:data/script/unique_help.bin:0009:1": "Requis pour l’événement de Thalie",
    "dngc:data/script/unique_help.bin:0010:0": "Fiole féerique",
    "dngc:data/script/unique_help.bin:0010:1": "Requis pour l’événement de Thalie",
    "dngc:data/script/unique_help.bin:0011:0": "Douceurs secrètes",
    "dngc:data/script/unique_help.bin:0011:1": "Requis pour l’événement de Thalie",
    "dngc:data/script/unique_help.bin:0012:0": "Lettre du Gardien",
    "dngc:data/script/unique_help.bin:0012:1": "Quête sec. : Le testament du Gardien",
})


def apply_map(bucket: str, mapping: dict[str, str]) -> int:
    p = TR_DIR / f"{bucket}.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    cnt = 0
    for e in d["entries"]:
        if e["id"] in mapping:
            e["fr"] = mapping[e["id"]]
            e["translation_status"] = "translated"
            e["validation_status"] = "auto_ok"
            cnt += 1
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False), encoding="utf-8")
    return cnt


def main():
    n_b = apply_map("bin_tables", LOT3_BIN)
    n_d = apply_map("dngc", LOT3_4_DNGC)
    print(f"Lots 3 & 4 applied: bin_tables={n_b}, dngc={n_d} (total +{n_b+n_d})")


if __name__ == "__main__":
    main()
