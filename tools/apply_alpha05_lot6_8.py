"""Apply Lot 6 (meatdic_race_help, team_name_help) and Lot 8 (LDS_msg, PartyChat, System_msg)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
TR_DIR = ROOT / "translations"

LOT6_DNGC: dict[str, str] = {}
_MEAT_HELP = [
    ("Démon", "Monstres humanoïdes équilibrés utilisant une magie avancée."),
    ("Rocher", "Minéraux animés dotés d’une défense exceptionnelle."),
    ("Cheval", "Bêtes agiles et gracieuses au combat."),
    ("Loup-garou", "Hommes-bêtes robustes capables de régénérer."),
    ("Oni", "Humanoïdes à la force colossale aux frappes puissantes."),
    ("Squelette", "Morts-vivants maintenus par la nécromancie."),
    ("Grenouille", "Reptiles bondissants qui narguent leurs proies."),
    ("Crabe", "Créatures aquatiques à la carapace très solide."),
    ("Tortue", "Reptiles protégés par une énorme carapace robuste."),
    ("Arbre", "Plantes dotées de volonté après des siècles de vie."),
    ("Champignon", "Plantes se fondant dans le décor pour tendre des embuscades."),
    ("Chimère", "Bêtes magiques issues de recherches sur la fusion animale."),
    ("Dinosaure", "Dragons anciens ayant jadis prospéré."),
    ("Araignée", "Insectes vicieux usant de tactiques variées."),
    ("Épée", "Lames célèbres animées par une puissante magie."),
    ("Scarabée", "Insectes rapides et résistants grâce à leur exosquelette."),
    ("Golem", "Créatures minérales façonnées par la magie."),
    ("Insectoïde", "Hommes-bêtes mêlant intelligence humaine et corps d’insecte."),
    ("Poisson", "Créatures aquatiques aussi à l’aise dans l’air que dans l’eau."),
    ("Gluant", "Créatures nées d’expériences magiques."),
    ("Zombie", "Morts-vivants ranimés par un virus étrange."),
    ("Pieuvre", "Créatures aquatiques attaquant avec leurs tentacules."),
    ("Papillon", "Insectes vifs répandant des écailles en vol."),
    ("Lézard", "Reptiles draconiques forts et endurants."),
    ("Tigre", "Bêtes redoutables surnommées les rois des animaux."),
    ("Dragon", "Seigneurs des dragons vénérés comme rois des créatures."),
    ("Oiseau", "Créatures ailées rapides et intelligentes."),
    ("Homme-oiseau", "Êtres mi-homme mi-oiseau aux attaques variées."),
    ("Fleur", "Plantes carnivores attaquant avec un pollen toxique."),
    ("Serpent", "Reptiles imprévisibles troublant leurs ennemis."),
    ("Naga", "Mi-femme mi-serpent usant de séduction au combat."),
    ("Ver", "Vers rendus gigantesques par la magie."),
    ("Œil", "Créatures visqueuses conçues pour la reconnaissance."),
    ("Fantôme", "Morts-vivants nés de la volonté des défunts."),
    ("Fée", "Créatures mignonnes dotées d’un grand pouvoir magique."),
    ("Ptérosaure", "Grands reptiles ailés filant à toute vitesse."),
    ("Virus", "Organismes qui infiltrent le corps pour attaquer."),
    ("Amibe", "Créatures se multipliant en se divisant."),
    ("Boss", "Monstres puissants barrant la route des héros."),
    ("Humain", "Humain"),
    ("Ésper", "Ésper"),
    ("Méca", "Méca"),
    ("Dieu", "Dieu"),
    ("Muse", "Muse"),
]
for i, (n, d) in enumerate(_MEAT_HELP):
    LOT6_DNGC[f"dngc:data/chara/meatdic_race_help.bin:{i:04d}:0"] = n
    LOT6_DNGC[f"dngc:data/chara/meatdic_race_help.bin:{i:04d}:1"] = d

_TEAMS = [
    ("Passion mutuelle", "Lien d’Amour dominant : chacun cherche le bonheur de l’autre."),
    ("Chien et chat", "Lien de Haine dominant : des disputes constantes."),
    ("Âmes sœurs", "Lien d’Amitié dominant : se comprennent sans un mot."),
    ("Rivalité", "Lien de Conflit dominant : le refus de perdre les pousse à progresser."),
    ("Vraie famille", "Lien de Famille dominant : une chaleur sincère les unit."),
    ("Loups solitaires", "Lien Solitaire dominant : chacun agit de son côté."),
    ("D’un même cœur", "Lien d’Entraide dominant : unis vers un même but."),
    ("Viser le sommet", "Lien de Rivalité dominant : la compétition les élève."),
    ("Inséparables", "Haine et Amour forts : un lien impossible à briser."),
    ("Âmes unies", "Amour et Amitié forts : une affection rayonnante."),
    ("Duo de feu", "Conflit et Amour forts : une tension électrique permanente."),
    ("Famille heureuse", "Famille et Amour forts : des sourires à chaque instant."),
    ("Seuls au monde", "Amour et Solitaire forts : ils n’ont d’yeux que l’un pour l’autre."),
    ("Destin partagé", "Amour et Entraide forts : liés pour le meilleur et pour le pire."),
    ("Amour vache", "Rivalité et Amour forts : une bagarre n’est jamais loin."),
    ("Faux ennemis", "Amitié et Haine fortes : incapables de vraiment se détester."),
    ("Méfiance", "Haine et Conflit forts : une méfiance réciproque."),
    ("Mauvais exemple", "Haine et Famille fortes : ils grandissent malgré leurs défauts."),
    ("Seul contre tous", "Solitaire et Haine forts : ne comptent que sur eux-mêmes."),
    ("Intérêts communs", "Entraide et Haine fortes : unis pour un objectif commun."),
    ("Ennemis jurés", "Haine et Rivalité fortes : ne se supportent pas."),
    ("Rivaux proches", "Amitié et Conflit forts : rivaux autant que meilleurs amis."),
    ("Famille de cœur", "Famille et Amitié fortes : liés comme des frères et sœurs."),
    ("Compagnons", "Amitié et Solitaire forts : soudés par les combats."),
    ("Même destinée", "Entraide et Amitié fortes : ensemble dans la victoire comme l’échec."),
    ("Amitié ardente", "Amitié et Rivalité fortes : une émulation inspirante."),
    ("Âge rebelle", "Conflit et Famille fortes : trop fiers pour se montrer tendres."),
    ("Têtes brûlées", "Solitaire et Conflit forts : rebelles envers tous."),
    ("Lutte de chefs", "Conflit et Entraide fortes : chacun veut mener le groupe."),
    ("Rivaux dignes", "Rivalité et Conflit forts : leur duel forge leur respect."),
    ("Famille calme", "Solitaire et Famille fortes : l’harmonie par la retenue."),
    ("Prospérité unie", "Famille et Entraide fortes : ils grandissent ensemble."),
    ("Cap sur le n°1", "Rivalité et Famille fortes : en lutte pour la première place."),
    ("Rencontre rare", "Entraide et Solitaire fortes : indépendants mais solidaires."),
    ("Fier solitaire", "Solitaire et Rivalité fortes : ne pensent qu’à surpasser les autres."),
    ("Équipe soudée", "Entraide et Rivalité fortes : chacun protège les arrières de l’autre."),
    ("Amis d’enfance", "Titre de départ : unis depuis aussi loin qu’ils s’en souviennent."),
]
for i, (n, d) in enumerate(_TEAMS):
    LOT6_DNGC[f"dngc:data/event/team_name_help.bin:{i:04d}:0"] = n
    LOT6_DNGC[f"dngc:data/event/team_name_help.bin:{i:04d}:1"] = d

LOT8_DMST: dict[str, str] = {
    # LDS_msg.mst
    "dmst:data/msg/LDS_msg.mst:0000:00": "Attention !\\nIl arrive droit sur toi !",
    "dmst:data/msg/LDS_msg.mst:0000:01": "Déesse",
    "dmst:data/msg/LDS_msg.mst:0000:02": "-",
    "dmst:data/msg/LDS_msg.mst:0001:00": "On l’a eu !",
    "dmst:data/msg/LDS_msg.mst:0001:01": "On l’a eu ?!",
    "dmst:data/msg/LDS_msg.mst:0001:02": "VICTOIRE ?",
    "dmst:data/msg/LDS_msg.mst:0001:03": "On l’a eu !",
    "dmst:data/msg/LDS_msg.mst:0001:04": "On l’a eu !",
    "dmst:data/msg/LDS_msg.mst:0001:05": "On l’a eu ?!",
    "dmst:data/msg/LDS_msg.mst:0001:06": "Héros",
    "dmst:data/msg/LDS_msg.mst:0001:07": "-",
    "dmst:data/msg/LDS_msg.mst:0002:00": "… !?",
    "dmst:data/msg/LDS_msg.mst:0002:01": "… !?",
    "dmst:data/msg/LDS_msg.mst:0002:02": "… !?",
    "dmst:data/msg/LDS_msg.mst:0002:03": "… !?",
    "dmst:data/msg/LDS_msg.mst:0002:04": "… !?",
    "dmst:data/msg/LDS_msg.mst:0002:05": "… !?",
    "dmst:data/msg/LDS_msg.mst:0002:06": "Héros",
    "dmst:data/msg/LDS_msg.mst:0002:07": "-",
    "dmst:data/msg/LDS_msg.mst:0003:00": "Oh non !",
    "dmst:data/msg/LDS_msg.mst:0003:01": "Déesse",
    "dmst:data/msg/LDS_msg.mst:0003:02": "-",
    "dmst:data/msg/LDS_msg.mst:0004:00": "Ne vous souciez pas de moi, attaquez !",
    "dmst:data/msg/LDS_msg.mst:0004:01": "Déesse",
    "dmst:data/msg/LDS_msg.mst:0004:02": "-",
    "dmst:data/msg/LDS_msg.mst:0005:00": "Cette lumière… malheur !",
    "dmst:data/msg/LDS_msg.mst:0005:01": "Déesse",
    "dmst:data/msg/LDS_msg.mst:0005:02": "-",
    "dmst:data/msg/LDS_msg.mst:0006:00": "Nous n’avons pas été assez rapides… !",
    "dmst:data/msg/LDS_msg.mst:0006:01": "Déesse",
    "dmst:data/msg/LDS_msg.mst:0006:02": "-",
    "dmst:data/msg/LDS_msg.mst:0007:00": "Il concentre son énergie !\\nArrêtez-le avant qu’il ne frappe !",
    "dmst:data/msg/LDS_msg.mst:0007:01": "Déesse",
    "dmst:data/msg/LDS_msg.mst:0007:02": "-",
    # PartyChat.mst
    "dmst:data/msg/PartyChat.mst:0000:00": "Un nouvel événement est disponible.\\pAppuyez sur X pour écouter les\\nconversations de vos compagnons.\\pSelon votre titre d’équipe,\\nde nouveaux événements peuvent\\papparaître et débloquer des trésors\\nou des objets rares.\\pPensez à changer de titre d’équipe\\npour tous les découvrir !\\pAppuyez sur X pour écouter\\nvos compagnons.",
    # System_msg.mst (41 entries)
    "dmst:data/msg/System_msg.mst:0000:00": "Kai rejoint l’équipe !",
    "dmst:data/msg/System_msg.mst:0001:00": "Masqué rejoint l’équipe !",
    "dmst:data/msg/System_msg.mst:0002:00": "Équipement de Masqué retrouvé !",
    "dmst:data/msg/System_msg.mst:0003:00": "« Rétrécis ! » obtenu !",
    "dmst:data/msg/System_msg.mst:0004:00": "« Rétrécis ! » utilisé !",
    "dmst:data/msg/System_msg.mst:0005:00": "Lin rejoint l’équipe !",
    "dmst:data/msg/System_msg.mst:0006:00": "Père rejoint l’équipe !",
    "dmst:data/msg/System_msg.mst:0007:00": "Otama rejoint l’équipe !",
    "dmst:data/msg/System_msg.mst:0008:00": "Rônin rejoint l’équipe !",
    "dmst:data/msg/System_msg.mst:0009:00": "La Déesse rejoint l’équipe !",
    "dmst:data/msg/System_msg.mst:0010:00": "Bienvenue !\\nQue puis-je faire pour vous ?",
    "dmst:data/msg/System_msg.mst:0011:00": "Bienvenue à l’Auberge du Voyageur !",
    "dmst:data/msg/System_msg.mst:0012:00": "Bienvenue !\\nQue désirez-vous ?",
    "dmst:data/msg/System_msg.mst:0013:00": "1 Kero le morceau.\\nVoulez-vous écouter ?",
    "dmst:data/msg/System_msg.mst:0014:00": "Relique « Miroir des Esprits » obtenue !",
    "dmst:data/msg/System_msg.mst:0015:00": "Relique « Œil du Phénix » obtenue !",
    "dmst:data/msg/System_msg.mst:0016:00": "Relique « Boussole miraculeuse » obtenue !",
    "dmst:data/msg/System_msg.mst:0017:00": "Relique « Torche solaire » obtenue !",
    "dmst:data/msg/System_msg.mst:0018:00": "Relique « Girouette des Vents » obtenue !",
    "dmst:data/msg/System_msg.mst:0019:00": "Relique « Statue d’Inugami » obtenue !",
    "dmst:data/msg/System_msg.mst:0020:00": "Relique « Bouclier Égide » obtenue !",
    "dmst:data/msg/System_msg.mst:0021:00": "Relique « Oreilles du Lapin lunaire » obtenue !",
    "dmst:data/msg/System_msg.mst:0022:00": "Relique « Cor du Dragon » obtenue !",
    "dmst:data/msg/System_msg.mst:0023:00": "Relique « Cristal de Force » obtenue !",
    "dmst:data/msg/System_msg.mst:0024:00": "Relique « Cristal de Célérité » obtenue !",
    "dmst:data/msg/System_msg.mst:0025:00": "Relique « Cristal d’Éther » obtenue !",
    "dmst:data/msg/System_msg.mst:0026:00": "Relique « Cristal de Foudre » obtenue !",
    "dmst:data/msg/System_msg.mst:0027:00": "Relique « Cristal de Poison » obtenue !",
    "dmst:data/msg/System_msg.mst:0028:00": "Relique « Cristal de Glace » obtenue !",
    "dmst:data/msg/System_msg.mst:0029:00": "Relique « Cristal de Feu » obtenue !",
    "dmst:data/msg/System_msg.mst:0030:00": "Vous pouvez désormais utiliser les Chaînes !",
    "dmst:data/msg/System_msg.mst:0031:00": "« Cristal de Carreau » obtenu !",
    "dmst:data/msg/System_msg.mst:0032:00": "« Potion supérieure » obtenue !",
    "dmst:data/msg/System_msg.mst:0033:00": "« Cristal de Trèfle » obtenu !",
    "dmst:data/msg/System_msg.mst:0034:00": "message supprimé",
    "dmst:data/msg/System_msg.mst:0035:00": "« Cristal de Cœur » obtenu !",
    "dmst:data/msg/System_msg.mst:0036:00": "« Cristal de Pique » obtenu !",
    "dmst:data/msg/System_msg.mst:0037:00": "Nouveau point de trésor ajouté !",
    "dmst:data/msg/System_msg.mst:0038:00": "Ma boutique a été saccagée,\\nmais voulez-vous acheter quelque chose ?",
    "dmst:data/msg/System_msg.mst:0039:00": "Urania est rentrée chez elle.",
    "dmst:data/msg/System_msg.mst:0040:00": "L’inventaire est plein.",
}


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
    n6 = apply_map("dngc", LOT6_DNGC)
    n8 = apply_map("dmst", LOT8_DMST)
    print(f"Lots 6 & 8 applied: dngc={n6}, dmst={n8} (total +{n6+n8})")


if __name__ == "__main__":
    main()
