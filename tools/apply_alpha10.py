"""Apply Alpha 10: NPC_msg.mst (51), Sraim.mst (97), world_010.mst (39), and skip arm9 bracket tag."""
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

A10_DMST: dict[str, str] = {
    # --- NPC_msg.mst (51) ---
    "dmst:data/msg/NPC_msg.mst:0000:00": "Commence par traverser la Grotte du Nord\\npour atteindre la ville.",
    "dmst:data/msg/NPC_msg.mst:0000:01": "Maître",
    "dmst:data/msg/NPC_msg.mst:0001:00": "Ho ho, déjà un trésor !\\pÉquipe cet objet pour\\npouvoir l’utiliser.",
    "dmst:data/msg/NPC_msg.mst:0001:01": "Maître",
    "dmst:data/msg/NPC_msg.mst:0002:00": "Tu t’habitues bien aux combats,\\nmais reste toujours sur tes gardes !",
    "dmst:data/msg/NPC_msg.mst:0002:01": "Maître",
    "dmst:data/msg/NPC_msg.mst:0003:00": "N’oublie jamais ce rythme !",
    "dmst:data/msg/NPC_msg.mst:0003:01": "Maître",
    "dmst:data/msg/NPC_msg.mst:0004:00": "La base d’Ashura se trouve dans la vallée du nord.",
    "dmst:data/msg/NPC_msg.mst:0004:01": "Maître",
    "dmst:data/msg/NPC_msg.mst:0005:00": "Des ennemis se cachent peut-être\\ndans l’ombre. Sois prudent.",
    "dmst:data/msg/NPC_msg.mst:0006:00": "Dépêchons-nous vers la base d’Ashura.",
    "dmst:data/msg/NPC_msg.mst:0007:00": "Cet endroit va exploser !\\nFuyons vite par cette sortie.",
    "dmst:data/msg/NPC_msg.mst:0008:00": "Ouf, quel soulagement !\\pMais Ashura est devenu plus fort\\navec ces Reliques et reviendra.",
    "dmst:data/msg/NPC_msg.mst:0009:00": "Alors on va s’occuper de lui\\navant qu’il ne frappe !",
    "dmst:data/msg/NPC_msg.mst:0009:01": "Alors on va l’arrêter\\navant qu’il ne frappe !",
    "dmst:data/msg/NPC_msg.mst:0009:02": "NOUS DEVONS LE VAINCRE\\nAVANT SON RETOUR !",
    "dmst:data/msg/NPC_msg.mst:0009:03": "Alors on va s’occuper de lui\\navant qu’il ne frappe !",
    "dmst:data/msg/NPC_msg.mst:0009:04": "Alors nous battre Ashura d’abord !",
    "dmst:data/msg/NPC_msg.mst:0009:05": "Alors on va l’arrêter\\navant qu’il ne frappe !",
    "dmst:data/msg/NPC_msg.mst:0010:00": "Quelle honte…\\pIls m’ont dépouillé de tout\\net je ne peux rien faire.\\pPardon…",
    "dmst:data/msg/NPC_msg.mst:0011:00": "La magie est inutile contre Ashura !\\nFais attention.",
    "dmst:data/msg/NPC_msg.mst:0012:00": "C’est un jour très important :\\nj’avais absolument besoin de ce remède.\\pJe croyais tout perdu.\\nMerci infiniment !",
    "dmst:data/msg/NPC_msg.mst:0013:00": "…On parlera plus tard.\\nDépêchons-nous !",
    "dmst:data/msg/NPC_msg.mst:0014:00": "Il faut empêcher Apollon\\nd’utiliser les Reliques !\\pVite !",
    "dmst:data/msg/NPC_msg.mst:0015:00": "La dernière Relique est gardée\\npar un ennemi terrifiant !\\pSois prudent !!",
    "dmst:data/msg/NPC_msg.mst:0016:00": "Il faut empêcher Apollon\\nd’utiliser les Reliques !\\pVite !",
    "dmst:data/msg/NPC_msg.mst:0017:00": "Nous pouvons arrêter Echigoya !\\nAllons vite au tribunal du magistrat !",
    "dmst:data/msg/NPC_msg.mst:0018:00": "Mon défunt père disait toujours que\\nle sous-sol d’Echigoya était suspect…",
    "dmst:data/msg/NPC_msg.mst:0019:00": "…Le Shogun devrait être\\nau donjon du château d’Edo…",
    "dmst:data/msg/NPC_msg.mst:0020:00": "…Ce Shogun imbécile…\\nil n’a pas pu organiser tout ça seul…",
    "dmst:data/msg/NPC_msg.mst:0021:00": "…Le château d’Edo est vaste.\\p…Restez tous sur vos gardes…",
    "dmst:data/msg/NPC_msg.mst:0022:00": "Quelles secousses !\\nLe Système de défense final s’est activé !\\pFaisons vite.",
    "dmst:data/msg/NPC_msg.mst:0023:00": "Gardez vos forces pour la fin :\\nnous en aurons besoin.",
    "dmst:data/msg/NPC_msg.mst:0024:00": "Des secousses pareilles…\\nc’est une première pour moi aussi.\\pÇa sent mauvais…",
    "dmst:data/msg/NPC_msg.mst:0025:00": "Prenez d’abord le couloir\\ntout à gauche vers le haut !",
    "dmst:data/msg/NPC_msg.mst:0026:00": "Il faut arrêter le Système de défense\\nfinal au plus vite !\\pDépêchons-nous.",
    "dmst:data/msg/NPC_msg.mst:0027:00": "Nous devons stopper le Système\\nde défense final à tout prix !",
    "dmst:data/msg/NPC_msg.mst:0028:00": "Ouvre le menu, choisis Aptitudes\\net équipe celle que tu veux.\\pQuand son panneau s’affiche en haut,\\nappuie sur le bouton Aptitude.\\pAttention : toutes ne fonctionnent pas\\npartout.",
    "dmst:data/msg/NPC_msg.mst:0029:00": "Les aptitudes de carte ont un nombre\\nd’utilisations limité.\\pUne nuit à l’auberge restaure\\ntoutes les charges.",
    "dmst:data/msg/NPC_msg.mst:0030:00": "Certaines Reliques débloquent\\nde nouvelles aptitudes de carte.",
    "dmst:data/msg/NPC_msg.mst:0031:00": "Certaines Reliques améliorent\\nla mini-carte sur l’écran inférieur.\\pGarde-la bien à l’œil !",
    "dmst:data/msg/NPC_msg.mst:0032:00": "Toucher un ennemi déclenche\\nimmédiatement un combat.",
    "dmst:data/msg/NPC_msg.mst:0033:00": "Les ennemis proches peuvent\\nrejoindre le combat en chaîne.\\pFais attention !",
    "dmst:data/msg/NPC_msg.mst:0034:00": "Appuie sur SELECT pour afficher\\nle statut du groupe.",
    "dmst:data/msg/NPC_msg.mst:0035:00": "L et R font tourner la caméra.\\nL+R la recentre.\\pCertaines zones bloquent\\nla rotation.",
    "dmst:data/msg/NPC_msg.mst:0036:00": "En combat, X permet de choisir\\nl’ordre de saisie des commandes.",
    "dmst:data/msg/NPC_msg.mst:0037:00": "B active ou coupe l’avance rapide\\npendant les combats.",
    "dmst:data/msg/NPC_msg.mst:0038:00": "Les Chaînes s’activent avec un\\nFil du Destin.\\pAppuie sur X quand le panneau\\napparaît pour frapper plus fort.\\pLe fil utilisé façonne vos relations\\net votre titre d’équipe !",
    "dmst:data/msg/NPC_msg.mst:0039:00": "Youpi !!\\pÀ L’AI-DE !",
    "dmst:data/msg/NPC_msg.mst:0040:00": "…Vite, au château d’Edo…",

    # --- Sraim.mst (97) ---
    "dmst:data/msg/Sraim.mst:0000:00": "Euh…\\nVous êtes les élèves du Maître ?",
    "dmst:data/msg/Sraim.mst:0000:01": "Euh…\\nVous êtes les élèves du Maître ?",
    "dmst:data/msg/Sraim.mst:0000:02": "EUH…\\nÉLÈVES DU MAÎTRE ?",
    "dmst:data/msg/Sraim.mst:0000:03": "Euh…\\nVous êtes les élèves du Maître ?",
    "dmst:data/msg/Sraim.mst:0000:04": "Euh…\\nToi élève du Maître ?",
    "dmst:data/msg/Sraim.mst:0000:05": "Euh…\\nVous êtes les élèves du Maître ?",
    "dmst:data/msg/Sraim.mst:0001:00": "?",
    "dmst:data/msg/Sraim.mst:0002:00": "Ah !\\nLes nouveaux élèves du Maître !",
    "dmst:data/msg/Sraim.mst:0003:00": "Oui.", "dmst:data/msg/Sraim.mst:0003:01": "Oui.",
    "dmst:data/msg/Sraim.mst:0003:02": "OUI.", "dmst:data/msg/Sraim.mst:0003:03": "Oui.",
    "dmst:data/msg/Sraim.mst:0003:04": "Oui.", "dmst:data/msg/Sraim.mst:0003:05": "Oui.",
    "dmst:data/msg/Sraim.mst:0004:00": "Alors le Maître vous a\\nparlé de moi !",
    "dmst:data/msg/Sraim.mst:0005:00": "Oui.\\pIl nous a dit de vous demander\\nsi nous avions des questions.",
    "dmst:data/msg/Sraim.mst:0005:01": "Oui.\\pIl nous a dit de vous demander\\nsi nous avions des questions.",
    "dmst:data/msg/Sraim.mst:0005:02": "OUI.\\pDEMANDE D’INFORMATIONS.",
    "dmst:data/msg/Sraim.mst:0005:03": "Oui.\\pIl nous a dit de vous demander\\nsi nous avions des questions.",
    "dmst:data/msg/Sraim.mst:0005:04": "Oui.\\pMaître dit demander à toi.",
    "dmst:data/msg/Sraim.mst:0005:05": "Oui.\\pIl nous a dit de vous demander\\nsi nous avions des questions.",
    "dmst:data/msg/Sraim.mst:0006:00": "Je vois.\\pJe parcours le monde pour aider\\nles jeunes aventuriers.",
    "dmst:data/msg/Sraim.mst:0007:00": "Pose-moi toutes les questions\\nque tu voudras !",
    "dmst:data/msg/Sraim.mst:0008:00": "Bonjour !\\nQue veux-tu savoir ?",
    "dmst:data/msg/Sraim.mst:0009:00": "…Quoi ?\\nTu me trouves bizarre ?",
    "dmst:data/msg/Sraim.mst:0010:00": "Ho…\\nTu m’as l’air plutôt costaud.",
    "dmst:data/msg/Sraim.mst:0011:00": "Je connais un bon endroit.\\nTu veux y aller ?",
    "dmst:data/msg/Sraim.mst:0012:00": "Tu y vas ?\\nChercher la force n’est pas un mal.",
    "dmst:data/msg/Sraim.mst:0013:00": "Te voilà enfin.\\pIci se trouve la Zone Obscure des Âmes.\\pTu y affronteras des ennemis éveillés\\nà la suite, sans pause.\\pSi tu perds, c’est fini.\\nBonne chance !",
    "dmst:data/msg/Sraim.mst:0014:00": "…Ta force actuelle ne te suffit pas.",
    "dmst:data/msg/Sraim.mst:0015:00": "Très bien.\\nJe vais te montrer un lieu spécial.",
    "dmst:data/msg/Sraim.mst:0016:00": "Va découvrir par toi-même\\nce qui t’attend au bout de la force.",
    "dmst:data/msg/Sraim.mst:0017:00": "Te voilà revenu.\\nJ’aime les cœurs vaillants.",
    "dmst:data/msg/Sraim.mst:0018:00": "Salut !\\pJe suis le messager des Muses !\\pJe t’invite dans un monde secret !",
    "dmst:data/msg/Sraim.mst:0019:00": "Un monde secret ?", "dmst:data/msg/Sraim.mst:0019:01": "Un monde secret ?",
    "dmst:data/msg/Sraim.mst:0019:02": "UN MONDE SECRET ?", "dmst:data/msg/Sraim.mst:0019:03": "Un monde secret ?",
    "dmst:data/msg/Sraim.mst:0019:04": "Monde secret ?", "dmst:data/msg/Sraim.mst:0019:05": "Un monde secret ?",
    "dmst:data/msg/Sraim.mst:0020:00": "Oui !\\nTu veux venir ?",
    "dmst:data/msg/Sraim.mst:0021:00": "J’en étais sûr !\\nEn route pour le Paradis des Muses !",
    "dmst:data/msg/Sraim.mst:0022:00": "Ah bon ?\\nReviens me voir quand tu veux !",
    "dmst:data/msg/Sraim.mst:0023:00": "Aller voir les Muses ?",
    "dmst:data/msg/Sraim.mst:0024:00": "En route vers le Monde des Muses !",
    "dmst:data/msg/Sraim.mst:0025:00": "Salut !\\pTu as assez de PM pour entrer !\\pLe Château du Destin s’est approché\\nde ce monde.\\pVeux-tu rencontrer les Moires ?",
    "dmst:data/msg/Sraim.mst:0026:00": "Salut !\\pLe Château du Destin est tout proche.\\pVeux-tu rencontrer les Déesses du Destin ?",
    "dmst:data/msg/Sraim.mst:0027:00": "En route vers le Château du Destin !",
    "dmst:data/msg/Sraim.mst:0028:00": "Salut !\\pNous veillons sur les Muses !",
    "dmst:data/msg/Sraim.mst:0029:00": "Hein ?\\nTu veux savoir qui je suis ?",
    "dmst:data/msg/Sraim.mst:0030:00": "Je suis le magasinier.\\nJe gère les entrepôts partout !",
    "dmst:data/msg/Sraim.mst:0031:00": "Bien sûr, je peux aussi garder\\ntes affaires gratuitement !",
    "dmst:data/msg/Sraim.mst:0032:00": "C’est simple : dépose et retire\\ntes objets quand tu veux.\\pSauf les objets d’événement :\\nje n’y touche plus !",
    "dmst:data/msg/Sraim.mst:0033:00": "Je garde tout sauf\\nles objets d’événement !",
    "dmst:data/msg/Sraim.mst:0034:00": "message supprimé",
    "dmst:data/msg/Sraim.mst:0035:00": "Hé, toi là-bas.\\nOui, toi !",
    "dmst:data/msg/Sraim.mst:0036:00": "Vends-moi tes objets !\\pJe les garde bien au chaud\\net te les revends plus tard\\n(un peu plus cher, bien sûr).",
    "dmst:data/msg/Sraim.mst:0037:00": "Alors, on fait affaire ?",
    "dmst:data/msg/Sraim.mst:0038:00": "Qualité garantie.",
    "dmst:data/msg/Sraim.mst:0039:00": "Hé hé, bon choix.",
    "dmst:data/msg/Sraim.mst:0040:00": "Dommage. À la prochaine.",
    "dmst:data/msg/Sraim.mst:0041:00": "Tu es encore trop vert pour\\nfaire affaire avec moi.",
    "dmst:data/msg/Sraim.mst:0042:00": "Salut.",
    "dmst:data/msg/Sraim.mst:0043:00": "Les trois sœurs du destin\\nt’attendent en haut des escaliers.\\pCertaines dorment encore.",
    "dmst:data/msg/Sraim.mst:0044:00": "Parle-moi quand tu voudras\\nrentrer dans ton monde.",
    "dmst:data/msg/Sraim.mst:0045:00": "Toi là-bas, tu as l’air fort.\\pJe connais un endroit fait pour toi.\\nTu veux y aller ?",
    "dmst:data/msg/Sraim.mst:0046:00": "Un lieu réservé à ceux qui\\nrisquent tout au combat.",
    "dmst:data/msg/Sraim.mst:0047:00": "Je savais que ça te plairait.\\nReviens quand tu veux.",
    "dmst:data/msg/Sraim.mst:0048:00": "Je reste ici un moment.\\nJe t’y envoie quand tu veux.",
    "dmst:data/msg/Sraim.mst:0049:00": "Tu es enfin arrivé ici.",
    "dmst:data/msg/Sraim.mst:0050:00": "Bienvenue à l’Arène des Morts !\\pAffronte les âmes d’anciens boss\\nen solo ou jusqu’à 4 en sans-fil DS.\\pAucun objet consommé, aucun gain\\nde stats, mais des prix selon ton titre\\nd’équipe ! Bonne chance !",
    "dmst:data/msg/Sraim.mst:0051:00": "Tu as l’air solide.\\nJ’aime ceux qui visent la force.",
    "dmst:data/msg/Sraim.mst:0052:00": "Ah bon.",
    "dmst:data/msg/Sraim.mst:0053:00": "Te voilà.\\pDes ennemis éveillés à leur vraie\\npuissance t’attendent ici.",
    "dmst:data/msg/Sraim.mst:0054:00": "Aucun repos permis ici.\\nLes vagues s’enchaînent sans répit.",
    "dmst:data/msg/Sraim.mst:0055:00": "Te revoilà.\\nReviens te battre quand tu veux.",
    "dmst:data/msg/Sraim.mst:0056:00": "Tu n’as pas assez de PM.\\nReviens quand tu en auras plus !",
    "dmst:data/msg/Sraim.mst:0057:00": "Salut !\\pLe Château du Destin s’est posé\\npour observer ce monde.\\pJe peux t’y envoyer quand tu veux !\\nAller au Monde des Muses ?",
    "dmst:data/msg/Sraim.mst:0058:00": "D’accord.\\nReviens quand tu voudras !",
    "dmst:data/msg/Sraim.mst:0059:00": "Nous observons le destin de ce monde.\\pL’ascension d’Apollon est-elle\\ninéluctable… ?",
    "dmst:data/msg/Sraim.mst:0060:00": "Nous observons le destin de ce monde.\\pL’ascension d’Apollon est-elle\\ninéluctable… ?",
    "dmst:data/msg/Sraim.mst:0061:00": "Nous observons le destin de ce monde.\\pL’ascension d’Apollon est-elle\\ninéluctable… ?",
    "dmst:data/msg/Sraim.mst:0062:00": "Allez, en route !",
    "dmst:data/msg/Sraim.mst:0063:00": "Retourner au monde précédent ?",
    "dmst:data/msg/Sraim.mst:0064:00": "Salut !\\nVoir les Déesses du Destin ?",
    "dmst:data/msg/Sraim.mst:0065:00": "Retourner au Monde des Muses ?",
    "dmst:data/msg/Sraim.mst:0066:00": "Parle-moi pour rentrer au\\nMonde des Muses.",
    "dmst:data/msg/Sraim.mst:0067:00": "Bienvenue à l’Arène des Morts !\\pAffronte les âmes d’anciens boss\\nen solo ou jusqu’à 4 en sans-fil DS.\\pAucun objet consommé, aucun gain\\nde stats, mais des prix selon ton titre\\nd’équipe ! Bonne chance !",
    "dmst:data/msg/Sraim.mst:0068:00": "Sois prudent.",
    "dmst:data/msg/Sraim.mst:0069:00": "C’est parti pour le 1er combat !",
    "dmst:data/msg/Sraim.mst:0070:00": "Pas mal !\\nVoici le 2e combat !",
    "dmst:data/msg/Sraim.mst:0071:00": "Ce n’est pas fini !\\nVoici le 3e combat !",
    "dmst:data/msg/Sraim.mst:0072:00": "Encore de la force ?\\nVoici le 4e combat !",
    "dmst:data/msg/Sraim.mst:0073:00": "Dernier effort !\\nVoici le combat final !",
    "dmst:data/msg/Sraim.mst:0074:00": "Te voilà sain et sauf.",
    "dmst:data/msg/Sraim.mst:0075:00": "Les trois sœurs du destin\\nt’attendent en haut des escaliers.",
    "dmst:data/msg/Sraim.mst:0076:00": "Te voilà de retour.",

    # --- world_010.mst (39) ---
    "dmst:data/msg/world_010.mst:0000:00": "Ce donjon est super perfide,\\nje te déconseille d’y entrer.",
    "dmst:data/msg/world_010.mst:0000:01": "Fée", "dmst:data/msg/world_010.mst:0000:02": "-",
    "dmst:data/msg/world_010.mst:0001:00": "Des Reliques ?",
    "dmst:data/msg/world_010.mst:0001:01": "Fée", "dmst:data/msg/world_010.mst:0001:02": "-",
    "dmst:data/msg/world_010.mst:0002:00": "Juste dans ce coffre !\\nIl n’y en a aucune autre ici.",
    "dmst:data/msg/world_010.mst:0002:01": "Fée", "dmst:data/msg/world_010.mst:0002:02": "-",
    "dmst:data/msg/world_010.mst:0003:00": "Alors ?\\nJ’avais raison, c’était perfide !",
    "dmst:data/msg/world_010.mst:0003:01": "Fée", "dmst:data/msg/world_010.mst:0003:02": "-",
    "dmst:data/msg/world_010.mst:0004:00": "Hé hé, je t’avais prévenu…\\pTiens, un secret : dehors, il y a\\nun type tout en noir.\\pParle-lui, il connaît un endroit\\nformidable !",
    "dmst:data/msg/world_010.mst:0004:01": "Fée", "dmst:data/msg/world_010.mst:0004:02": "-",
    "dmst:data/msg/world_010.mst:0005:00": "Hm, alors tant pis pour toi !",
    "dmst:data/msg/world_010.mst:0005:01": "Fée", "dmst:data/msg/world_010.mst:0005:02": "-",
    "dmst:data/msg/world_010.mst:0006:00": "Tu as conquis ce donjon.\\pLaisse-moi tester si ta force\\nest véritable.",
    "dmst:data/msg/world_010.mst:0006:01": "Gluant démon", "dmst:data/msg/world_010.mst:0006:02": "-",
    "dmst:data/msg/world_010.mst:0007:00": "Bonne réponse.\\pNe te retiens pas !",
    "dmst:data/msg/world_010.mst:0007:01": "Gluant démon", "dmst:data/msg/world_010.mst:0007:02": "-",
    "dmst:data/msg/world_010.mst:0008:00": "Je comprends.\\pNe pas combattre est aussi\\nune forme de force.",
    "dmst:data/msg/world_010.mst:0008:01": "Gluant démon", "dmst:data/msg/world_010.mst:0008:02": "-",
    "dmst:data/msg/world_010.mst:0009:00": "Impressionnant… ta force est réelle.\\pVa voir mon compagnon dans la\\nVille des Géants : il te guidera\\nvers un lieu encore plus intense.",
    "dmst:data/msg/world_010.mst:0009:01": "Gluant démon", "dmst:data/msg/world_010.mst:0009:02": "-",
    "dmst:data/msg/world_010.mst:0010:00": "Le titre de « plus fort »\\nte revient peut-être.",
    "dmst:data/msg/world_010.mst:0010:01": "Gluant démon", "dmst:data/msg/world_010.mst:0010:02": "-",
    "dmst:data/msg/world_010.mst:0011:00": "Accès à la Zone Obscure des Âmes débloqué !",
    "dmst:data/msg/world_010.mst:0011:01": "Système", "dmst:data/msg/world_010.mst:0011:02": "-",
    "dmst:data/msg/world_010.mst:0012:00": "Mon compagnon dans la Ville des Géants\\nt’aidera à devenir plus fort.",
    "dmst:data/msg/world_010.mst:0012:01": "Gluant démon", "dmst:data/msg/world_010.mst:0012:02": "-",
}


def main():
    p = TR_DIR / "dmst.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    cnt = 0
    for e in d["entries"]:
        if e["id"] in A10_DMST:
            e["fr"] = A10_DMST[e["id"]]
            e["translation_status"] = "translated"
            e["validation_status"] = "auto_ok"
            cnt += 1
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False), encoding="utf-8")

    pe = TR_DIR / "exec_strings.json"
    de = json.loads(pe.read_text(encoding="utf-8"))
    for e in de["entries"]:
        if e["id"] == "arm9:0x04EC30":
            e["translation_status"] = "skipped"
            e["validation_status"] = "auto_ok"
    pe.write_text(json.dumps(de, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"Alpha 10 applied: dmst +{cnt}, arm9:0x04EC30 skipped")

    out_rom = ROOT / "work/build/saga2_fr_alpha10.nds"
    rep = rebuild_rom.build_rom(tr_dir=TR_DIR, out_rom=out_rom, inject_fonts=True, update_banner=True, verify_reopen=True)
    rom = ndspy.rom.NintendoDSRom.fromFile(str(out_rom))
    ov1_data = bytearray(rom.files[1])
    ov1_reps = [e for e in de["entries"] if e["source_file"] == "overlay_0001.bin" and e.get("fr")]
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
    a9_reps = [e for e in de["entries"] if e["source_file"] == "arm9.bin" and e.get("fr")]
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
    (ROOT / "reports/build_alpha10.json").write_text(json.dumps(rep, indent=2, ensure_ascii=False), encoding="utf-8")
    patch_rep = make_patch.make_and_verify_patch(
        ROOT / "work/roms/saga2_jp.nds", out_rom, ROOT / "patches/saga2_fr_alpha10.xdelta", make_patch.find_xdelta()
    )
    (ROOT / "reports/patch_saga2_fr_alpha10.json").write_text(json.dumps(patch_rep, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"ROM: {out_rom} ({rep['output_size']}B, SHA256={rep['output_sha256']})")
    print(f"Replaced files: {rep['replaced_files_count']} | Replaced structured strings: {rep['replaced_strings_count']}")
    print(f"PATCH: {patch_rep['patch_file']} ({patch_rep['patch_size']}B, verified={patch_rep['verified_exact']})")


if __name__ == "__main__":
    main()
