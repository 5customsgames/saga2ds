"""Apply Lot 7 (world_000.mst complete) and Lot 9 (Apollon.mst, Gimmick_msg.mst complete)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
TR_DIR = ROOT / "translations"


def add_variants(out: dict[str, str], prefix: str, lines: list[str], speaker: str | None = None, tag: str | None = "-"):
    for i, line in enumerate(lines):
        out[f"{prefix}:{i:02d}"] = line
    nxt = len(lines)
    if speaker is not None:
        out[f"{prefix}:{nxt:02d}"] = speaker
        nxt += 1
    if tag is not None:
        out[f"{prefix}:{nxt:02d}"] = tag


LOT7_9: dict[str, str] = {}

# === world_000.mst (0000..0033 complete) ===
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0000", ["…(主人公名),\\n…(主人公名) !"], "Père")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0001", [
    "…Hein, hmm…\\nC’est toi, papa… ? Qu’y a-t-il ?",
    "…Hein, hmm…\\nC’est toi, papa… ? Qu’y a-t-il ?",
    "…Bip, bzzz…\\nPère… ? Quelle est la requête ?",
    "…Hein, hmm…\\nC’est toi, papa… ? Qu’y a-t-il ?",
    "…Hein, hmm…\\nPapa… ? Ça va ?",
    "…Hein, hmm…\\nC’est toi, papa… ? Qu’y a-t-il ?",
], "Héros")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0002", ["Je dois partir en voyage,\\n(主人公名).\\pIl y a quelque chose que\\nje veux te confier."], "Père")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0003", ["Hé, (主人公名) !\\nRéveille-toi !!"], "Père")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0004", [
    "Quoi… ? Je dors encore…",
    "Quoi… ? J’ai sommeil…",
    "QUOI… ? MODE VEILLE…",
    "Quoi… ? J’ai sommeil…",
    "Quoi… ? Moi dodo…",
    "Quoi… ? J’ai sommeil…",
], "Héros")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0005", ["(主人公名), écoute-moi bien !"], "Père")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0006", ["Ne donne ceci à personne.\\nC’est compris ?"], "Père")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0007", [
    "Tu repars déjà ?",
    "Tu repars déjà ?",
    "VOUS REPARTEZ ENCORE ?",
    "Tu repars déjà ?",
    "Papa repart déjà ?",
    "Tu repars déjà ?",
], "Héros")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0008", ["Oui.\\nPrends soin de ta mère."], "Père")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0009", [
    "Ouais… reviens vite…",
    "Oui… reviens vite…",
    "BIEN… REVENEZ VITE…",
    "Oui… reviens vite…",
    "D’accord… reviens vite…",
    "Oui… reviens vite…",
], "Héros")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0010", ["…Promis.\\nSois fort."], "Père")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0011", [
    "Pourquoi papa sort toujours\\npar la fenêtre ?\\pEt qu’est-ce que c’est que ça… ?",
    "Pourquoi papa sort toujours\\npar la fenêtre ?\\pEt qu’est-ce que c’est… ?",
    "POURQUOI PÈRE SORT-IL PAR\\nLA FENÊTRE ?\\pET QUEL EST CET OBJET… ?",
    "Pourquoi papa sort toujours\\npar la fenêtre ?\\pEt qu’est-ce que c’est… ?",
    "Pourquoi papa sort par fenêtre ?\\pEt quoi être ça… ?",
    "Pourquoi papa sort toujours\\npar la fenêtre ?\\pEt qu’est-ce que c’est… ?",
], "Héros")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0012", [
    "Maman… dis…",
    "Maman… dis…",
    "MÈRE… PARDON…",
    "Maman… dis…",
    "Maman… euh…",
    "Maman… dis…",
], "Héros")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0013", ["Oui, mon trésor ?"], "Mère")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0014", ["Dis-moi franchement\\nce que tu as sur le cœur."], "Mère")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0015", [
    "Papa… je veux partir à sa recherche.",
    "Papa… je veux partir à sa recherche.",
    "JE VEUX RETROUVER PÈRE.",
    "Papa… je veux partir à sa recherche.",
    "Papa… moi vouloir chercher papa.",
    "Papa… je veux partir à sa recherche.",
], "Héros")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0016", ["Oh…"], "Mère")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0017", ["Je savais que ce jour finirait par arriver."], "Mère")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0018", ["Tu as l’esprit d’aventure de ton père."], "Mère")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0019", [
    "Mais je m’inquiète pour toi, maman.",
    "Mais je m’inquiète pour toi, maman.",
    "MAIS JE M’INQUIÈTE POUR VOUS.",
    "Mais je m’inquiète pour toi, maman.",
    "Mais moi inquiet pour maman.",
    "Mais je m’inquiète pour toi, maman.",
], "Héros")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0020", [
    "Tu iras bien toute seule ?",
    "Tu iras bien toute seule ?",
    "IREZ-VOUS BIEN SEULE ?",
    "Tu iras bien toute seule ?",
    "Maman va bien toute seule ?",
    "Tu iras bien toute seule ?",
], "Héros")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0021", ["Oh là là !\\pDepuis quand es-tu devenu\\nsi attentionné envers ta mère ?"], "Mère")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0022", ["C’est plutôt pour toi que je m’inquiète.\\pTu es aussi téméraire que ton père."], "Mère")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0023", ["…"] * 6, "Héros")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0024", ["…Va, mon enfant."], "Mère")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0025", ["Oui…", "Oui…", "BIEN…", "Oui…", "D’accord…", "Oui…"], "Héros")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0026", ["Dis à ton père que\\nje vais très bien."], "Mère")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0027", ["Ouais…", "Oui…", "OUI…", "Oui…", "D’accord…", "Oui…"], "Héros")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0028", ["Allez, file vite !"], "Mère")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0029", [
    "…Maman, je…",
    "…Maman, je…",
    "…MÈRE, JE…",
    "…Maman, je…",
    "…Maman, moi…",
    "…Maman, je…",
], "Héros")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0030", ["N’oublie pas d’aller\\nsaluer le Maître aussi."], "Mère")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0031", [
    "Oui.\\pMaman, je reviendrai avec papa,\\nc’est promis.",
    "Oui.\\pMaman, je reviendrai avec papa,\\nc’est promis.",
    "OUI.\\pMÈRE, JE RAMÈNERAI PÈRE.",
    "Oui.\\pMaman, je reviendrai avec papa,\\nc’est promis.",
    "Oui.\\pMaman, moi revenir avec papa.",
    "Oui.\\pMaman, je reviendrai avec papa,\\nc’est promis.",
], "Héros")
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0032", ["Les années passèrent,\\net (主人公名) grandit."] * 6, "Message système", tag=None)
add_variants(LOT7_9, "dmst:data/msg/world_000.mst:0033", ["Relique « Miroir des Esprits » obtenue !"] * 6, "Message système", tag=None)

# === Apollon.mst (0000..0016 complete) ===
add_variants(LOT7_9, "dmst:data/msg/Apollon.mst:0000", ["Vous croyez pouvoir me vaincre si facilement ?"], "Apollon")
add_variants(LOT7_9, "dmst:data/msg/Apollon.mst:0001", ["Ce Bouclier Égide me protège\\nde toutes vos attaques."], "Apollon")
add_variants(LOT7_9, "dmst:data/msg/Apollon.mst:0002", ["J’ai acquis une puissance magique\\nsans égale."], "Apollon")
add_variants(LOT7_9, "dmst:data/msg/Apollon.mst:0003", ["Goûtez donc au tranchant de\\nla Masamune !"], "Apollon")
add_variants(LOT7_9, "dmst:data/msg/Apollon.mst:0004", ["Le voilà, le voilà !"], "Apollon")
add_variants(LOT7_9, "dmst:data/msg/Apollon.mst:0005", ["Bien, commençons !"], "Apollon")
add_variants(LOT7_9, "dmst:data/msg/Apollon.mst:0006", ["Q-qu’est-ce que c’est ?!\\nMon corps… !"], "Apollon")
add_variants(LOT7_9, "dmst:data/msg/Apollon.mst:0007", ["Qu’est-il arrivé ?!"], "Apollon")
add_variants(LOT7_9, "dmst:data/msg/Apollon.mst:0008", [
    "Tes Reliques sont\\nincomplètes !",
    "Tes Reliques sont\\nincomplètes !",
    "VOS RELIQUES SONT\\nINCOMPLÈTES !",
    "Tes Reliques sont\\nincomplètes !",
    "Toi pas avoir\\ntoutes Reliques !",
    "Tes Reliques sont\\nincomplètes !",
], "Héros")
add_variants(LOT7_9, "dmst:data/msg/Apollon.mst:0009", ["Malédiction…\\nColonel… tu m’as piégé !!"], "Apollon")
add_variants(LOT7_9, "dmst:data/msg/Apollon.mst:0010", ["Mon corps… se désagrège…"], "Apollon")
add_variants(LOT7_9, "dmst:data/msg/Apollon.mst:0011", ["Malheur !\\nApollon va exploser !!"], "Père")
add_variants(LOT7_9, "dmst:data/msg/Apollon.mst:0012", ["Apollon a explosé !"], "Message système")
add_variants(LOT7_9, "dmst:data/msg/Apollon.mst:0013", ["(主人公名) !\\nAttention !!"], "Père")
add_variants(LOT7_9, "dmst:data/msg/Apollon.mst:0014", [
    "La dernière Relique est là !",
    "La dernière Relique est là !",
    "LA DERNIÈRE RELIQUE EST ICI !",
    "La dernière Relique est là !",
    "Dernière Relique être là !",
    "La dernière Relique est là !",
], "Héros")
add_variants(LOT7_9, "dmst:data/msg/Apollon.mst:0015", ["Père a protégé (主人公名)\\net encaissé les dégâts."], "Message système")
add_variants(LOT7_9, "dmst:data/msg/Apollon.mst:0016", ["Père s’est effondré."], "Message système")

# === Gimmick_msg.mst (0000..0040 complete) ===
_GIM_SIMPLE = {
    0: "Nous sommes enfermés !!",
    1: "Battez-nous pour ouvrir\\ncette porte !",
    2: "Oh !",
    3: "Un nouveau challenger !\\nBravo d’être arrivé jusqu’ici.",
    4: "Seigneur Ashura est redoutable !\\nTu devrais rebrousser chemin.",
    5: "Si tu tiens vraiment à y aller…\\nbonne chance.\\pAshura t’attend au dernier étage.",
    6: "Alors ?\\nTu as pris peur ?",
    7: "Oh, c’est vous !",
    8: "Vous avez vaincu Ashura !\\pFini les combats inutiles.\\nMerci !",
    9: "Je vous en suis reconnaissant !",
    10: "Hm ?",
    11: "Qui es-tu ?!",
    12: "Un intrus !\\nC’est ça !!",
    13: "Hé hé… j’ai verrouillé la porte !\\nPersonne ne s’échappe !",
    14: "La clé a ouvert la porte !",
    15: "Hm ?",
    16: "C’est la salle des officiers.\\nInterdit aux sous-fifres !",
    17: "Et c’est moi l’officier !\\pComment ignorer un chef tel que moi ?",
    18: "Tant pis.\\nTu vas apprendre à me craindre.",
    19: "« Clé du cachot » obtenue !",
    20: "Il faut plus de Reliques\\npour ouvrir cette porte !",
    21: "Allez !\\nAllons vite retrouver Kai !!",
    29: "Entrée impossible !",
    30: "La porte s’ouvre !",
    31: "C’est verrouillé.",
    32: "Le fusuma ne s’ouvrira\\nqu’après notre défaite !",
    33: "P…r…o…i…e…",
    34: "La porte ne s’ouvrira pas\\nsans nous vaincre.",
    35: "En avant !!",
    36: "Ce n’est pas fini !",
    37: "Ce n’est pas encore terminé !",
    38: "Par ici !",
    39: "Par ici !",
    40: "1 Kero le morceau.\\nVoulez-vous écouter ?",
}
for bi, text in _GIM_SIMPLE.items():
    LOT7_9[f"dmst:data/msg/Gimmick_msg.mst:{bi:04d}:00"] = text

for bi, ord_txt, tail in (
    (22, "la 1re", "Allons vite à la suivante !!"),
    (23, "la 2e", "Allons vite à la suivante !!"),
    (24, "la 3e", "Allons vite à la suivante !!"),
    (25, "la 4e", "Dépêchons-nous !!"),
    (26, "la 5e", "Dépêchons-nous !!"),
    (27, "la 6e", "Plus qu’à aller dans sa tête."),
    (28, "la dernière", "Retournons dehors !!"),
):
    add_variants(LOT7_9, f"dmst:data/msg/Gimmick_msg.mst:{bi:04d}", [
        f"Et de {ord_txt} !\\n{tail}",
        f"Et de {ord_txt} !\\n{tail}",
        f"NUMÉRO {bi-21} ACQUIS !\\n{tail.upper()}",
        f"Et de {ord_txt} !\\n{tail}",
        f"Ça fait {ord_txt} !\\n{tail}",
        f"Et de {ord_txt} !\\n{tail}",
    ], speaker=None, tag=None)


def main():
    p = TR_DIR / "dmst.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    cnt = 0
    for e in d["entries"]:
        if e["id"] in LOT7_9:
            e["fr"] = LOT7_9[e["id"]]
            e["translation_status"] = "translated"
            e["validation_status"] = "auto_ok"
            cnt += 1
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Lots 7 & 9 applied: dmst +{cnt}")


if __name__ == "__main__":
    main()
