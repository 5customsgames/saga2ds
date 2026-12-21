"""Apply Lot 5 French translations (subevent_title, subevent_title_close, tutorial_main_help)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
TR_DIR = ROOT / "translations"

LOT5: dict[str, str] = {}

_SUB_TITLES = [
    "Une nouvelle rencontre", "La quête d’un proche", "Qu’avez-vous perdu ?", "Le prisonnier",
    "Le papillon manipulé", "La belle guerrière", "La charmante sirène", "Le shamisen",
    "Rencontre angélique", "Éclats de soleil", "L’étoile fraise", "L’être capricieux",
    "Lune protectrice", "L’élixir du papillon", "Preuve de force", "Cristal des mers",
    "Mélodie envoûtante", "Messager céleste", "La Fileuse du sort", "La Tisseuse",
    "La Parque qui tranche", "Joyau des Amoureux", "Joyau de Force", "Joyau du Soleil",
    "Joyau de l’Empereur", "Joyau du Fou", "Joyau du Diable", "Joyau de la Lune",
    "Joyau du Monde", "L’être admiré", "Dernières paroles", "Le métier de mon père",
    "Celui qui n’a pu fuir", "Le testament égaré", "Paroles transmises", "L’homme masqué",
    "Un séisme !", "Tortue en détresse", "Quêteur de force", "Quêteur de savoir",
    "Le fan du Guide Viande", "L’arrivée du Haniwa", "Passe-temps du Maître 1", "Passe-temps du Maître 2",
    "Légende du dieu dragon", "Quêteur d’élégance", "Le contenu du coffre", "Fleurs du désert",
    "Quêteur de Reliques", "Trésor des Géants", "Héritage de la sirène", "Quêteur de souvenirs",
    "Individus suspects", "Une odeur étrange", "Quêteur de bonheur", "Le secret du magistrat",
    "Quêteur de légendes", "Les liens du groupe", "Le centre des mondes", "Rencontre avec Gob-man",
    "Rapport de Gob-man 1", "Rapport de Gob-man 2", "Rapport de Gob-man 3", "Bric-à-brac de Gob-man",
    "L’élève du Maître", "Le guide", "Le magasinier", "Le contrebandier",
    "Le lieu du combat", "Maître des Chaînes",
]
for i, t in enumerate(_SUB_TITLES):
    LOT5[f"dngc:data/event/subevent_title.bin:{i:04d}:0"] = t
    LOT5[f"dngc:data/event/subevent_title.bin:{i:04d}:1"] = t
LOT5["dngc:data/event/subevent_title.bin:0070:0"] = "???"
LOT5["dngc:data/event/subevent_title.bin:0070:1"] = "Pas encore consultable"

_SUB_CLOSE_HINTS = [
    "Quelque chose se passe près de la Ville du Départ…",
    "Quelque chose se passe aux Ruines des Dieux anciens…",
    "Quelque chose se passe à la Ville du Désert…",
    "Quelque chose se passe à la Tour d’Ashura…",
    "Quelque chose se passe à la Ville des Géants…",
    "Quelque chose se passe près du Temple d’Isis…",
    "Quelque chose se passe au Port…",
    "Quelque chose se passe dans plusieurs tavernes…",
    "Quelque chose se passe dans les Jardins des Muses…",
    "Quelque chose se passe dans les Jardins des Muses…",
    "Quelque chose se passe dans les Jardins des Muses…",
    "Quelque chose se passe dans les Jardins des Muses…",
    "Quelque chose se passe dans les Jardins des Muses…",
    "Quelque chose se passe dans les Jardins des Muses…",
    "Quelque chose se passe dans les Jardins des Muses…",
    "Quelque chose se passe dans les Jardins des Muses…",
    "Quelque chose se passe dans les Jardins des Muses…",
    "Quelque chose se passe dans les Jardins des Muses…",
    "Quelque chose se passe au Château du Destin…",
    "Quelque chose se passe au Château du Destin…",
    "Quelque chose se passe au Château du Destin…",
    "Un événement temporaire se déroule près d’un dieu nouveau…",
    "Un événement temporaire se déroule près d’un dieu nouveau…",
    "Un événement temporaire se déroule près d’un dieu nouveau…",
    "Un événement temporaire se déroule près d’un dieu nouveau…",
    "Un événement temporaire se déroule près d’un dieu nouveau…",
    "Un événement temporaire se déroule près d’un dieu nouveau…",
    "Un événement temporaire se déroule près d’un dieu nouveau…",
    "Un événement temporaire se déroule près d’un dieu nouveau…",
    "Un événement temporaire se déroule à la Ville du Départ…",
    "Quelque chose se passe aux Ruines des Dieux anciens…",
    "Un événement temporaire se déroule à la Base des Gardiens…",
    "Un événement temporaire se déroule à la Base des Gardiens…",
    "Un événement temporaire se déroule à Nihonbashi…",
    "Quelque chose se passe dans la Ville finale…",
    "Un événement temporaire se déroule à la Tour d’Ashura…",
    "Un événement temporaire se déroule dans la Mégalopole de Vénus…",
    "Un événement temporaire se déroule à Nihonbashi…",
    "Quelque chose se passe au Temple d’Isis…",
    "Quelque chose se passe à la Ville des Géants…",
    "Quelque chose se passe dans la Ville du Nord…",
    "Un événement temporaire se déroule au Temple central…",
    "Quelque chose se passe dans la Ville du Nord…",
    "Quelque chose se passe dans la Ville d’Ashura…",
    "Quelque chose se passe au Port…",
    "Quelque chose se passe à Jokamachi…",
    "Quelque chose se passe dans la Ville d’Ashura…",
    "Quelque chose se passe à la Ville du Désert…",
    "Quelque chose se passe à la Ville du Désert…",
    "Quelque chose se passe à la Ville des Géants…",
    "Quelque chose se passe au Port…",
    "Quelque chose se passe dans la Ville de Lin…",
    "Un événement temporaire se déroule à la Ville des Gardiens…",
    "Quelque chose se passe au Village d’Antony…",
    "Quelque chose se passe au Village d’Antony…",
    "Quelque chose se passe à Jokamachi…",
    "Quelque chose se passe à Nihonbashi…",
    "Quelque chose se passe dans la Ville finale…",
    "Quelque chose se passe au niveau le plus bas…",
    "Quelque chose se passe à la Tour d’Ashura…",
    "Quelque chose se passe dans la Ville du Nord…",
    "Quelque chose se passe dans la Mégalopole de Vénus…",
    "Quelque chose se passe dans la Ville finale…",
    "Quelque chose se passe dans la Ville finale…",
    "Quelque chose se passe dans plusieurs villes…",
    "Quelque chose se passe dans plusieurs villes…",
    "Quelque chose se passe dans plusieurs villes…",
    "Quelque chose se passe dans plusieurs villes…",
    "Quelque chose se passe dans l’Arène des Morts…",
    "Enregistre les chaînes utilisées en combat.",
    "Pas encore consultable",
]
for i, h in enumerate(_SUB_CLOSE_HINTS):
    LOT5[f"dngc:data/event/subevent_title_close.bin:{i:04d}:0"] = "???"
    LOT5[f"dngc:data/event/subevent_title_close.bin:{i:04d}:1"] = h

_TUT_MAIN = [
    ("Les Humains", "Écouter des explications sur les Humains."),
    ("Les Éspers", "Écouter des explications sur les Éspers."),
    ("Les Monstres", "Écouter des explications sur les Monstres."),
    ("Les Mécas", "Écouter des explications sur les Mécas."),
    ("Les Combats", "Écouter des explications sur les combats."),
    ("Reliques & Aptitudes", "Écouter des explications sur les Reliques et aptitudes."),
    ("L’entrepôt", "Écouter des explications sur l’entrepôt."),
    ("Les Muses", "Écouter des explications sur les Muses."),
    ("Les Moires", "Écouter des explications sur les Moires."),
    ("Trésors enfouis", "Écouter des explications sur les trésors enfouis."),
    ("L’au-delà", "Écouter des explications sur l’au-delà."),
    ("????????", "Pas encore consultable"),
]
for i, (t, d) in enumerate(_TUT_MAIN):
    LOT5[f"dngc:data/event/tutorial_main_help.bin:{i:04d}:0"] = t
    LOT5[f"dngc:data/event/tutorial_main_help.bin:{i:04d}:1"] = d


def main():
    p = TR_DIR / "dngc.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    cnt = 0
    for e in d["entries"]:
        if e["id"] in LOT5:
            e["fr"] = LOT5[e["id"]]
            e["translation_status"] = "translated"
            e["validation_status"] = "auto_ok"
            cnt += 1
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Lot 5 applied: dngc +{cnt}")


if __name__ == "__main__":
    main()
