"""Apply Alpha 06 (lot 1): tutorial_sub_help.bin (72) + mainevent_message.bin (318)."""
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

A06_DNGC: dict[str, str] = {
    # tutorial_sub_help.bin (72 / 72 — Robot terminology!)
    "dngc:data/event/tutorial_sub_help.bin:0000:0": "Les traits des Humains",
    "dngc:data/event/tutorial_sub_help.bin:0000:1": "Écouter une explication sur les traits des Humains.",
    "dngc:data/event/tutorial_sub_help.bin:0001:0": "La maîtrise des armes",
    "dngc:data/event/tutorial_sub_help.bin:0001:1": "Découvrir la maîtrise d’arme propre aux Humains.",
    "dngc:data/event/tutorial_sub_help.bin:0002:0": "Les traits des Éspers",
    "dngc:data/event/tutorial_sub_help.bin:0002:1": "Écouter une explication sur les traits des Éspers.",
    "dngc:data/event/tutorial_sub_help.bin:0003:0": "Les capacités spéciales",
    "dngc:data/event/tutorial_sub_help.bin:0003:1": "Découvrir les capacités spéciales propres aux Éspers.",
    "dngc:data/event/tutorial_sub_help.bin:0004:0": "Les traits des Monstres",
    "dngc:data/event/tutorial_sub_help.bin:0004:1": "Découvrir les traits propres aux Monstres.",
    "dngc:data/event/tutorial_sub_help.bin:0005:0": "Manger de la viande",
    "dngc:data/event/tutorial_sub_help.bin:0005:1": "Comprendre l’évolution des Monstres par la viande.",
    "dngc:data/event/tutorial_sub_help.bin:0006:0": "Les traits des Robots",
    "dngc:data/event/tutorial_sub_help.bin:0006:1": "Découvrir les traits propres aux Robots.",
    "dngc:data/event/tutorial_sub_help.bin:0007:0": "L’équipement des Robots",
    "dngc:data/event/tutorial_sub_help.bin:0007:1": "Comprendre les règles d’équipement propres aux Robots.",
    "dngc:data/event/tutorial_sub_help.bin:0008:0": "Qui sont les Déesses du Destin ?",
    "dngc:data/event/tutorial_sub_help.bin:0008:1": "En apprendre plus sur les Déesses du Destin.",
    "dngc:data/event/tutorial_sub_help.bin:0009:0": "Où les rencontrer ?",
    "dngc:data/event/tutorial_sub_help.bin:0009:1": "Découvrir comment rencontrer les Moires.",
    "dngc:data/event/tutorial_sub_help.bin:0010:0": "Qui est Lachésis ?",
    "dngc:data/event/tutorial_sub_help.bin:0010:1": "En apprendre plus sur Lachésis.",
    "dngc:data/event/tutorial_sub_help.bin:0011:0": "Qui est Clotho ?",
    "dngc:data/event/tutorial_sub_help.bin:0011:1": "En apprendre plus sur Clotho.",
    "dngc:data/event/tutorial_sub_help.bin:0012:0": "Qui est Atropos ?",
    "dngc:data/event/tutorial_sub_help.bin:0012:1": "En apprendre plus sur Atropos.",
    "dngc:data/event/tutorial_sub_help.bin:0013:0": "Les Fils du Destin",
    "dngc:data/event/tutorial_sub_help.bin:0013:1": "Comprendre le rôle des Fils du Destin.",
    "dngc:data/event/tutorial_sub_help.bin:0014:0": "Qui sont les Muses ?",
    "dngc:data/event/tutorial_sub_help.bin:0014:1": "En apprendre plus sur les Muses.",
    "dngc:data/event/tutorial_sub_help.bin:0015:0": "Où rencontrer les Muses ?",
    "dngc:data/event/tutorial_sub_help.bin:0015:1": "Découvrir comment trouver les Muses.",
    "dngc:data/event/tutorial_sub_help.bin:0016:0": "L’évaluation de Calliope",
    "dngc:data/event/tutorial_sub_help.bin:0016:1": "Comprendre les critères de combat de Calliope.",
    "dngc:data/event/tutorial_sub_help.bin:0017:0": "L’évaluation de Polynia",
    "dngc:data/event/tutorial_sub_help.bin:0017:1": "Comprendre les critères de combat de Polynia.",
    "dngc:data/event/tutorial_sub_help.bin:0018:0": "L’évaluation de Melmène",
    "dngc:data/event/tutorial_sub_help.bin:0018:1": "Comprendre les critères de combat de Melmène.",
    "dngc:data/event/tutorial_sub_help.bin:0019:0": "L’évaluation d’Eutère",
    "dngc:data/event/tutorial_sub_help.bin:0019:1": "Comprendre les critères de combat d’Eutère.",
    "dngc:data/event/tutorial_sub_help.bin:0020:0": "L’évaluation de Thalie",
    "dngc:data/event/tutorial_sub_help.bin:0020:1": "Comprendre les critères de combat de Thalie.",
    "dngc:data/event/tutorial_sub_help.bin:0021:0": "L’évaluation de Repsira",
    "dngc:data/event/tutorial_sub_help.bin:0021:1": "Comprendre les critères de combat de Repsira.",
    "dngc:data/event/tutorial_sub_help.bin:0022:0": "L’évaluation de Lio",
    "dngc:data/event/tutorial_sub_help.bin:0022:1": "Comprendre les critères de combat de Lio.",
    "dngc:data/event/tutorial_sub_help.bin:0023:0": "L’évaluation d’Érato",
    "dngc:data/event/tutorial_sub_help.bin:0023:1": "Comprendre les critères de combat d’Érato.",
    "dngc:data/event/tutorial_sub_help.bin:0024:0": "L’évaluation d’Urania",
    "dngc:data/event/tutorial_sub_help.bin:0024:1": "Comprendre les critères de combat d’Urania.",
    "dngc:data/event/tutorial_sub_help.bin:0025:0": "Que sont les Chaînes ?",
    "dngc:data/event/tutorial_sub_help.bin:0025:1": "En apprendre plus sur les Chaînes.",
    "dngc:data/event/tutorial_sub_help.bin:0026:0": "Les rencontres en chaîne",
    "dngc:data/event/tutorial_sub_help.bin:0026:1": "Comprendre les rencontres en chaîne.",
    "dngc:data/event/tutorial_sub_help.bin:0027:0": "L’évaluation de combat",
    "dngc:data/event/tutorial_sub_help.bin:0027:1": "Comprendre l’évaluation de fin de combat.",
    "dngc:data/event/tutorial_sub_help.bin:0028:0": "Que sont les Reliques ?",
    "dngc:data/event/tutorial_sub_help.bin:0028:1": "En apprendre plus sur les Reliques.",
    "dngc:data/event/tutorial_sub_help.bin:0029:0": "Les aptitudes de carte",
    "dngc:data/event/tutorial_sub_help.bin:0029:1": "En apprendre plus sur les aptitudes de carte.",
    "dngc:data/event/tutorial_sub_help.bin:0030:0": "Les trésors enfouis",
    "dngc:data/event/tutorial_sub_help.bin:0030:1": "En apprendre plus sur les trésors enfouis.",
    "dngc:data/event/tutorial_sub_help.bin:0031:0": "Où les trouver ?",
    "dngc:data/event/tutorial_sub_help.bin:0031:1": "Repérer les trésors grâce aux points de trésor.",
    "dngc:data/event/tutorial_sub_help.bin:0032:0": "L’entrepôt",
    "dngc:data/event/tutorial_sub_help.bin:0032:1": "Comprendre le fonctionnement de l’entrepôt.",
    "dngc:data/event/tutorial_sub_help.bin:0033:0": "L’Arène des Morts",
    "dngc:data/event/tutorial_sub_help.bin:0033:1": "En apprendre plus sur l’Arène des Morts.",
    "dngc:data/event/tutorial_sub_help.bin:0034:0": "La Zone Obscure des Âmes",
    "dngc:data/event/tutorial_sub_help.bin:0034:1": "En apprendre plus sur la Zone Obscure des Âmes.",
    "dngc:data/event/tutorial_sub_help.bin:0035:0": "????????",
    "dngc:data/event/tutorial_sub_help.bin:0035:1": "Pas encore consultable",
}

# mainevent_message.bin (159 pairs = 318 entries)
_ME_ROWS = [
    ("L’aube de la légende", "Le héros décide de partir à la recherche\\nde son père disparu depuis des années."),
    ("Le Départ", "Le jour du départ."),
    ("Le Départ", "Bien que le héros veuille partir seul,\\nses amis insistent pour l’accompagner."),
    ("Le Départ", "Guidé par les Reliques confiées par son père,\\nle héros quitte son village natal."),
    ("Le Départ", "En chemin, le Maître du village prend congé\\npour veiller sur le village. Le vrai voyage commence."),
    ("Le prêtre guérisseur", "Première ville visitée après le départ du Maître."),
    ("Le prêtre guérisseur", "Les habitants évoquent les Ruines\\ndes Dieux anciens."),
    ("Le prêtre guérisseur", "Le héros entend parler d’un prêtre\\ndoté d’un pouvoir de guérison."),
    ("Le prêtre guérisseur", "Selon les rumeurs, le Temple d’Isis\\nse trouve à l’ouest."),
    ("Le prêtre guérisseur", "Le prêtre se révèle être une jeune femme\\nd’une grande beauté."),
    ("Sur les traces du père", "Le héros obtient des nouvelles de son père\\nd’une source inattendue."),
    ("Sur les traces du père", "Il part vers les Ruines des Dieux anciens\\nsur la piste de son père."),
    ("Sur les traces du père", "Mais deux individus suspects attendent\\ndans les ruines !"),
    ("Sur les traces du père", "Pensant à des voleurs de Reliques, le groupe\\nles suit et découvre les sbires d’Ashura."),
    ("Sur les traces du père", "Les sbires d’Ashura s’emparent de toutes\\nles Reliques que possédait le duo."),
    ("Les Reliques dérobées", "Le groupe accompagne Kai vers la base\\nd’Ashura pour reprendre les Reliques !"),
    ("Les Reliques dérobées", "Trop tard : une partie des Reliques a déjà\\nété envoyée à Ashura."),
    ("Les Reliques dérobées", "À la mort du chef de la base,\\ncelle-ci explose."),
    ("Le complot d’Ashura", "Après l’explosion, un calme temporaire\\nrevient dans le monde."),
    ("Le complot d’Ashura", "Mais Ashura détient la force des Reliques\\net peut frapper à tout moment."),
    ("Le complot d’Ashura", "Les héros gagnent le Monde du Désert\\npour contrecarrer les plans d’Ashura."),
    ("Le complot d’Ashura", "Là-bas, ils rencontrent un mystérieux\\ninconnu nommé Masqué."),
    ("Le trésor caché", "Ashura vaincu, Masqué quitte le groupe\\nune fois sa mission accomplie."),
    ("Le trésor caché", "Inquiétés par les dernières paroles d’Ashura,\\nles héros se précipitent auprès de Kai."),
    ("Le trésor caché", "Les sbires d’Ashura se sont déjà introduits\\ndans le corps de Kai."),
    ("Le trésor caché", "La fée de Kai leur apprend qu’il faut\\nse miniaturiser pour la sauver."),
    ("Le trésor caché", "Ils visent alors le Monde des Géants\\npour obtenir le secret de la miniaturisation."),
    ("L’héritage des Géants", "Dans la Ville des Géants, le héros\\nretrouve enfin son père."),
    ("L’héritage des Géants", "Mais celui-ci repart aussitôt vers\\nd’autres mondes chercher des Reliques."),
    ("L’héritage des Géants", "Pour sauver Kai, le groupe enquête\\nsur la tribu des Géants."),
    ("L’héritage des Géants", "Renseignés par Johnny, ils partent\\nvers les Ruines des Géants."),
    ("Dans le corps de Kai", "Grâce au secret des Géants, ils reviennent\\nprès de Kai et pénètrent en elle."),
    ("Dans le corps de Kai", "Après avoir réuni les Reliques éparses,\\nils gagnent la tête de Kai pour la dernière."),
    ("Dans le corps de Kai", "Dans sa tête, une cellule puissante\\nprotège la dernière Relique."),
    ("Dans le corps de Kai", "La cellule vaincue, ils quittent le corps\\nde Kai avec toutes les Reliques."),
    ("Dans le corps de Kai", "Kai, rétablie, les attend à la sortie."),
    ("L’énigme d’Apollon", "Après avoir quitté Kai, le groupe\\nrejoint le monde suivant."),
    ("L’énigme d’Apollon", "Un dieu nouveau nommé Apollon\\nrègne sur ce monde."),
    ("L’énigme d’Apollon", "Apollon propose d’aider les héros\\nà réunir les Reliques."),
    ("L’énigme d’Apollon", "L’emplacement des Reliques est caché\\ndans une énigme."),
    ("L’énigme d’Apollon", "« Là où le vent souffle sous la terre. »"),
    ("L’énigme d’Apollon", "« Là où la flamme brûle sous l’eau. »"),
    ("L’énigme d’Apollon", "« Là où l’ombre naît de la lumière. »"),
    ("L’énigme d’Apollon", "Que peut bien signifier cette énigme ?"),
    ("La rencontre de Lin", "Au pied des montagnes, on parle\\nd’une jeune fille nommée Lin."),
    ("La rencontre de Lin", "Lin n’étant pas revenue de la caverne,\\nle groupe part à sa recherche."),
    ("La rencontre de Lin", "À l’intérieur, ils trouvent Lin en difficulté."),
    ("Le dieu de la montagne", "Alors qu’ils sortent avec Lin,\\nle Dieu de la montagne les attaque."),
    ("Le dieu de la montagne", "Grâce à l’aide de Lin,\\nils repoussent le Dieu de la montagne."),
    ("Le dieu de la montagne", "La caverne correspond à la première énigme :\\n« Là où le vent souffle sous la terre. »"),
    ("Doutes sur mon père", "En raccompagnant Lin chez elle,\\nune silhouette inattendue les attend."),
    ("Doutes sur mon père", "Lin, sa mère… et le père du héros\\nsont tous réunis là."),
    ("Doutes sur mon père", "Voyant la joie de son père pour Lin,\\nle héros s’enfuit, le cœur brisé."),
    ("Doutes sur mon père", "Ses compagnons, incrédules, se lancent\\naussitôt à sa poursuite."),
    ("Volcan sous-marin", "Un volcan brûle d’un rouge ardent\\nsous la surface de la mer."),
    ("Volcan sous-marin", "C’est la deuxième énigme d’Apollon :\\n« Là où la flamme brûle sous l’eau. »"),
    ("Caverne de lumière", "Une grotte si éblouissante qu’on n’y voit rien :\\nles ténèbres nées de la lumière."),
    ("Caverne de lumière", "C’est la dernière énigme d’Apollon :\\n« Là où l’ombre naît de la lumière. »"),
    ("Ville des héros", "Dans la ville abritant la base des Gardiens,\\nle groupe apprend le mot-clé « Thème des héros »."),
    ("Ville des héros", "Sur conseil du barman, ils lancent\\n« Thème des héros » sur le juke-box."),
    ("Ville des héros", "Un pan de mur du pub s’ouvre\\net des Gardiens en surgissent !"),
    ("Ville des héros", "Pris pour des intrus, les héros sont\\narrêtés par les Gardiens."),
    ("La ville attaquée", "Jetés en cellule, ils exigent\\nque le geôlier les libère."),
    ("La ville attaquée", "C’est alors que le père du héros apparaît."),
    ("La ville attaquée", "Le héros est stupéfait : le geôlier\\nl’appelle « Colonel »."),
    ("La ville attaquée", "Grâce à son père, le groupe est libéré."),
    ("La ville attaquée", "Sur son conseil, ils se reposent\\ndans une salle de la base."),
    ("La ville attaquée", "Une violente explosion les réveille en sursaut."),
    ("La ville attaquée", "La base subit l’assaut d’un ennemi inconnu."),
    ("La ville attaquée", "Ils retrouvent le père et tentent de fuir."),
    ("L’ombre du père", "Les héros parviennent à quitter la base."),
    ("L’ombre du père", "Mais des ennemis les attendent\\ndevant le Pilier céleste."),
    ("L’ombre du père", "Avec l’aide du père, ils découvrent\\nque Lin a été enlevée."),
    ("L’ombre du père", "Ils partent avec lui secourir Lin."),
    ("Au-delà du chagrin", "Le père disparaît avec l’ennemi,\\nmais celui-ci revient seul !"),
    ("Au-delà du chagrin", "Submergé par la rage, le héros l’affronte."),
    ("Au-delà du chagrin", "L’ennemi vaincu, ils ramènent Lin\\nchez sa mère qui les attend."),
    ("Au-delà du chagrin", "Le lien unissant le père à Lin\\net sa mère est alors révélé."),
    ("Au-delà du chagrin", "Reprenant la volonté de son père,\\nle héros jure de réunir les Reliques."),
    ("Mégalopole", "Le monde suivant est gouverné\\npar la déesse Vénus."),
    ("Mégalopole", "Vénus règne selon son bon plaisir."),
    ("Mégalopole", "Ils rencontrent Olivia, inquiète\\npour son amant exilé de la ville."),
    ("Mégalopole", "Soudain, un séisme fait surgir un volcan\\nsur l’emplacement d’anciennes ruines."),
    ("Le dilemme d’Antony", "Autorisés à sortir, ils découvrent dans la forêt\\nle village des exilés."),
    ("Le dilemme d’Antony", "Ils y rencontrent Antony, l’amant d’Olivia."),
    ("Le dilemme d’Antony", "Entendant parler d’égouts, ils s’y rendent\\nà la recherche de Reliques."),
    ("Le dilemme d’Antony", "À leur retour, le mariage d’Olivia et Julius\\nest déjà annoncé."),
    ("Le dilemme d’Antony", "Bouleversé, Antony suit le groupe\\net leur dérobe une Relique."),
    ("Serments de mensonges", "La cérémonie de mariage commence."),
    ("Serments de mensonges", "Vénus force Olivia à prononcer ses vœux."),
    ("Serments de mensonges", "Antony surgit alors, Relique en main !"),
    ("Serments de mensonges", "Mais Vénus le repousse violemment."),
    ("Serments de mensonges", "Olivia blesse son propre visage pour défendre\\nAntony, déclenchant la colère de Vénus."),
    ("Serments de mensonges", "Les héros défient alors Vénus."),
    ("Serments de mensonges", "Vénus disparaît et les deux amants\\nquittent la salle, enfin heureux."),
    ("Course de dragons", "Une course de dragons est organisée par Apollon."),
    ("Course de dragons", "Attirés par la Relique promise,\\nles héros s’inscrivent."),
    ("Course de dragons", "Les pièges du parcours éliminent\\nles concurrents un par un."),
    ("Course de dragons", "Le groupe franchit tous les obstacles\\net passe la ligne d’arrivée !"),
    ("Le détective rusé", "À Jokamachi, des samouraïs étranges\\nprovoquent les héros."),
    ("Le détective rusé", "La détective Otama intervient alors\\npour calmer l’altercation."),
    ("Le détective rusé", "La bande du Tenchû-Gumi s’enfuit\\nen proférant des injures."),
    ("Le détective rusé", "Otama s’éloigne aussitôt,\\nl’air très affairé."),
    ("Le serment d’Otama", "À Nihonbashi, les héros retrouvent Otama."),
    ("Le serment d’Otama", "Ils apprennent ses soucis et les sombres\\nrumeurs visant Echigoya."),
    ("Le serment d’Otama", "Le groupe décide d’enquêter\\ndirectement chez Echigoya."),
    ("Le crime étouffé", "Avec les aveux d’Echigoya, ils croisent\\nDenpachi en pleine panique."),
    ("Le crime étouffé", "Ils suivent Otama à bord\\ndu navire d’Echigoya."),
    ("Le crime étouffé", "Dans la cale se trouvent Otama et Rônin."),
    ("Le crime étouffé", "Otama y découvre des marchandises\\nde contrebande."),
    ("Le crime étouffé", "Ils se rendent au tribunal du magistrat\\npour arrêter Echigoya."),
    ("Le crime étouffé", "Mais l’affaire a déjà été étouffée."),
    ("Le mal rôde à Edo", "Otama soupçonne le magistrat et la police\\nd’être complices d’Echigoya."),
    ("Le mal rôde à Edo", "Denpachi, épuisé, se réfugie alors\\ndans la maison avec Rônin."),
    ("Le mal rôde à Edo", "Ils décident de s’infiltrer\\nchez Echigoya."),
    ("Le mal rôde à Edo", "Dans le sous-sol, ils surprennent\\nune réunion secrète !"),
    ("Grande bataille d’Edo", "Otama s’effondre en découvrant que\\nle Shogun est derrière tout cela."),
    ("Grande bataille d’Edo", "Rônin révèle alors sa véritable mission."),
    ("Grande bataille d’Edo", "Alliés à Rônin le Gardien, ils partent\\nvers le château d’Edo."),
    ("Grande bataille d’Edo", "Dans le château attend le vrai cerveau :\\nl’Ôgosho, qui manipulait le Shogun !"),
    ("Grande bataille d’Edo", "Avec l’aide de Rônin, le complot de l’Ôgosho\\nest brisé et la paix revient à Edo."),
    ("Caprice des fées", "Une fée se tient à l’entrée\\nd’une grotte mystérieuse."),
    ("Caprice des fées", "Elle indique la seule Relique du lieu\\net déconseille d’aller plus loin."),
    ("Caprice des fées", "Les héros ignorent son avertissement\\net la retrouvent à la sortie."),
    ("Caprice des fées", "D’un sourire malicieux, la fée leur demande\\nce qu’ils en ont pensé."),
    ("L’heure du serment", "Les héros atteignent enfin\\nle Palais du Valhalla vivants."),
    ("L’heure du serment", "Odin les défie en duel."),
    ("Le vrai visage d’Apollon", "Apollon attend les héros."),
    ("Le vrai visage d’Apollon", "Il envoie son serviteur prendre\\nles Reliques par la force."),
    ("Le vrai visage d’Apollon", "Son serviteur vaincu, Apollon révèle\\nses otages avec un sourire cruel."),
    ("Le vrai visage d’Apollon", "Impuissant, le héros se voit confisquer\\ntoutes ses Reliques."),
    ("Le vrai visage d’Apollon", "Apollon s’en va devenir le dieu unique."),
    ("Le retour du père", "Privé de ses Reliques, le héros\\nest prêt à abandonner."),
    ("Le retour du père", "Soudain, la voix de son père — cru mort —\\nretentit et ravive son courage !"),
    ("Le retour du père", "La vérité sur les Reliques est révélée :\\ntout espoir n’est pas perdu."),
    ("La dernière Relique", "Le groupe part chercher la dernière Relique\\ndans un ultime donjon."),
    ("La dernière Relique", "Au fond veille une redoutable machine\\nde mort chargée de la protéger !"),
    ("Combat fatal", "Ils foncent vers le Temple central\\npour stopper Apollon."),
    ("Combat fatal", "Trop tard : les Reliques ont déjà servi."),
    ("Combat fatal", "Les héros défient tout de même Apollon."),
    ("Combat fatal", "Le duel contre Apollon est héroïque."),
    ("Combat fatal", "Transformé par les Reliques, Apollon\\ndevient surpuissant."),
    ("Combat fatal", "Mais les Reliques incomplètes s’emballent\\net Apollon explose !"),
    ("Renaissance de la Déesse", "En protégeant les héros de l’explosion,\\nle père est gravement blessé."),
    ("Renaissance de la Déesse", "Ils décident d’utiliser les Reliques\\npour le sauver."),
    ("Renaissance de la Déesse", "Toutes les Reliques fusionnent\\net achèvent la Statue de la Déesse."),
    ("Renaissance de la Déesse", "La Statue se met à briller."),
    ("Le centre des mondes", "La lumière révèle la splendide Déesse."),
    ("Le centre des mondes", "Par son pouvoir, la vie du père est sauvée."),
    ("Le centre des mondes", "Mais l’équilibre du monde vacille :\\nle Système de défense final s’active !"),
    ("Le centre des mondes", "Le monde risque l’effondrement."),
    ("Le centre des mondes", "La Déesse demande l’aide des héros."),
    ("Le centre des mondes", "Ensemble, ils gagnent le centre du monde\\npour stabiliser le cœur."),
    ("Légende des Reliques", "La bataille finale est terminée."),
    ("Légende des Reliques", "Les héros ont écrit leur propre légende :\\nla légende des Reliques."),
    ("Légende des Reliques", "Promettant de la transmettre, ils rejoignent\\nle monde céleste où attend le père."),
    ("Légende des Reliques", "Avec lui, ils rentrent au village\\noù attend la mère."),
    ("Légende des Reliques", "Et déjà, un nouveau voyage commence."),
    ("???", "Pas encore disponible."),
]
for i, (t, d) in enumerate(_ME_ROWS):
    A06_DNGC[f"dngc:data/event/mainevent_message.bin:{i:04d}:0"] = t
    A06_DNGC[f"dngc:data/event/mainevent_message.bin:{i:04d}:1"] = d


def main():
    p = TR_DIR / "dngc.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    cnt = 0
    for e in d["entries"]:
        if e["id"] in A06_DNGC:
            e["fr"] = A06_DNGC[e["id"]]
            e["translation_status"] = "translated"
            e["validation_status"] = "auto_ok"
            cnt += 1
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Alpha 06 lot 1 applied: dngc +{cnt}")

    out_rom = ROOT / "work/build/saga2_fr_alpha06_lot1.nds"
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
    (ROOT / "reports/build_alpha06_lot1.json").write_text(json.dumps(rep, indent=2, ensure_ascii=False), encoding="utf-8")

    xdelta_bin = make_patch.find_xdelta()
    patch_rep = make_patch.make_and_verify_patch(
        ROOT / "work/roms/saga2_jp.nds",
        out_rom,
        ROOT / "patches/saga2_fr_alpha06_lot1.xdelta",
        xdelta_bin,
    )
    (ROOT / "reports/patch_saga2_fr_alpha06_lot1.json").write_text(
        json.dumps(patch_rep, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print(f"ROM: {out_rom} ({rep['output_size']}B, SHA256={rep['output_sha256']})")
    print(f"Replaced files: {rep['replaced_files_count']} | Replaced structured strings: {rep['replaced_strings_count']}")
    print(f"PATCH: {patch_rep['patch_file']} ({patch_rep['patch_size']}B, verified={patch_rep['verified_exact']})")


if __name__ == "__main__":
    main()
