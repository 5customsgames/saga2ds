"""Apply Alpha 12: SUBEVENT12.mst (58), world_014.mst (88), tutorial.mst (132), world_002.mst (164)."""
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

SUBEVENT12_FR: dict[str, str] = {
    "やあ。\\pボクは生命の秘密を調べているんだ。": "Salut !\\pJ’étudie les secrets de la vie.",
    "君たちはモンスターの変身を\\nどれだけ図鑑に登録しているかな。\\p肉食いは、すばらしい生命の神秘なんだ！": "Combien de transformations de monstres\\navez-vous enregistrées dans votre guide ?\\pManger de la viande est un merveilleux mystère !",
    "さて、君たちは知っているかな？": "Dites, est-ce que vous le savez ?",
    "「スライム」と「ジャガー」で\\n変身するものとは？": "En quoi se transforme-t-on avec\\nun « Gluant » et un « Jaguar » ?",
    "君たちが持っている\\n肉食い図鑑にのっているかい？": "Est-ce inscrit dans votre\\nGuide des viandes ?",
    "すばらしい！\\nちゃんと図鑑にのっているね！": "Merveilleux !\\nC’est bien inscrit dans votre guide !",
    "君たちも肉食いのすばらしさを\\n知っているんだね！": "Vous aussi, vous connaissez la beauté\\nde manger de la viande !",
    "でも、そのていどじゃまだまだだよ。\\nもっと、肉食いの神秘にふれるといい。": "Mais ce n’est que le début !\\nCreusez encore le mystère de la viande.",
    "これはボクからのプレゼントだよ！": "Voici un petit cadeau de ma part !",
    "『ハイポーション』を手に入れた！": "« Super Potion » obtenue !",
    "肉食いは、\\nすばらしい生命の神秘なんだよ！": "Manger de la viande est un merveilleux\\nmystère de la vie !",
    "残念だよ…\\nどうやら図鑑にのっていないようだね…": "Dommage…\\nOn dirait que ce n’est pas dans votre guide…",
    "どうやら、君たちは\\n肉食いのすばらしさを知らないんだね…": "On dirait que vous ne connaissez pas encore\\nla splendeur de manger de la viande…",
    "とても残念だよ。\\n早く肉食いの神秘に気付いてくれたまえ！": "Quel dommage.\\nOuvrez vite les yeux sur ce grand mystère !",
    "やあ。\\p君たちはモンスターの肉食いを\\nどれだけ知っているかな。\\p肉食いは、いまだ明かされない\\n生命のなぞなんだよ！": "Salut !\\pQue savez-vous sur la viande de monstre ?\\pC’est encore l’une des grandes énigmes\\nde la vie !",
    "「人面花」と「ミミズ」で\\n変身するものとは？": "En quoi se transforme-t-on avec une\\n« Fleur à visage » et un « Ver géant » ?",
    "君たちも肉食いのとりこなんだね！": "Vous aussi, vous êtes fascinés\\npar la viande de monstre !",
    "君たちとは話が合いそうだ！\\pでも、ボクのレベルには\\nまだ届いていないみたいだね！": "On va bien s’entendre !\\pMais vous n’avez pas encore\\nmon niveau !",
    "早く君たちと夜が明けるまで\\n肉食いについて語り合いたいよ。": "J’ai hâte de discuter de viande\\navec vous jusqu’à l’aube !",
    "そうそう、今回は\\nこれをプレゼントしよう！": "Ah, cette fois, prenez ceci\\nen cadeau !",
    "『サブマシンガン』を手に入れた！": "« Mitraillette » obtenue !",
    "肉食いは、いまだ明かされない\\n生命のなぞなんだよ！": "Manger de la viande est une grande énigme\\nencore irrésolue !",
    "どうやら、君たちの\\nレベルはそのていどみたいだね。": "On dirait que votre niveau s’arrête là…",
    "君たちとなら肉食いについて\\n語り合えると思っていたんだけどね…": "Je pensais qu’on pourrait en discuter\\nlonguement, pourtant…",
    "やあ。\\p君たちはモンスターの肉食いを\\nどれだけ知っているかな。\\p肉食いできる種族こそ\\n進化した生命なんだよ！": "Salut !\\pLes espèces capables de manger de la viande\\nsont les formes de vie les plus évoluées !",
    "「ハチ女」と「ハーピー」で\\n変身するものとは？": "En quoi se transforme-t-on avec une\\n« Femme-abeille » et une « Harpie » ?",
    "君たちも進化した生命に\\n興味があるんだね！\\pボクはかならず解明してみせるよ！": "Vous vous intéressez aussi à l’évolution !\\pJe percerai ce mystère un jour !",
    "君たちとはいい関係が\\nきずけそうだよ。": "Je sens qu’on va devenir de grands amis !",
    "正解した君たちには、これをあげよう。": "Pour votre bonne réponse, voici un cadeau !",
    "『手榴弾』を手に入れた！": "« Grenades » obtenues !",
    "さくじょメッセージ": "message supprimé",
    "肉食いできる種族こそ\\n進化した生命なんだよ！": "Seules les espèces évoluées peuvent\\nmanger de la viande de monstre !",
    "君たちの肉食いへの熱意は\\nそんなものなのかい？": "Votre passion pour la viande\\nse limite donc à ça ?",
    "君たちの本気をボクに見せてくれ！": "Montrez-moi que vous êtes sérieux !",
    "やあ。\\p君たちはモンスターの肉食いを\\nどれだけ知っているかな。\\p肉食いこそが世界のなぞを解くカギなんだ！\\p今回が最後の問題だよ。": "Salut !\\pManger de la viande est la clé qui résout\\nles mystères du monde !\\pVoici ma dernière question.",
    "「ヤングドラゴン」と「カラス天狗」で\\n変身するものとは？": "En quoi se transforme-t-on avec un\\n« Dragon » et un « Tengu corbeau » ?",
    "君たちの肉食いに対する熱い想いは\\nたしかに受け取ったよ！\\pどうやら、ボクは\\n君たちのことを認めないと\\pいけないようだね！": "J’ai bien senti votre passion brûlante\\npour la viande de monstre !\\pIl faut bien que je m’incline\\net que je vous reconnaisse !",
    "君たちこそ肉食いをきわめし者だよ！！": "Vous êtes de vrais maîtres de la viande !!",
    "さあ、受け取ってくれ！\\nボクからの友情の証だよ！": "Tenez, acceptez ceci !\\nC’est la preuve de notre amitié !",
    "『コテージ』を手に入れた！": "« Refuge » obtenu !",
    "世界のなぞを解くのは\\n君たちなのかもしれない！\\pボクは新たな神秘を探すとするよ！": "C’est peut-être vous qui résoudrez\\nles mystères du monde !\\pJe vais chercher de nouvelles énigmes !",
    "また、いつの日かここをたずねてくれ！\\n待っているよ！": "Revenez me voir un jour !\\nJe vous attendrai !",
    "いや、君たちはきっと肉食いの神秘にふれ\\nそのすばらしさを探し求めるだろう。": "Non, je sais que vous finirez par découvrir\\nla splendeur de manger de la viande.",
    "いつかその日がくるのを信じているよ！\\nでは、またいつか会おう！": "Je crois en ce jour !\\nÀ bientôt !",
    "肉食いこそが\\n世界のなぞをとくカギなんだよ！": "Manger de la viande est la clé\\ndes mystères du monde !",
}

WORLD_014_FR: dict[str, str] = {
    "(主人公名)\\n…(主人公名)！": "(主人公名)\\n… (主人公名) !",
    "父親": "Père",
    "…ん、んー……父さんか。\\n…ナニ？": "… Mmh… papa ?\\n… Qu’y a-t-il ?",
    "…ん、んー……父サンか。\\n…ナニ？": "… Mmh… Papa ?\\n… QUOI ?",
    "主人公": "Héros",
    "お父さんは旅に出ねばならん。": "Ton père doit partir en voyage.",
    "今度は何を探しに？": "Que vas-tu chercher cette fois ?",
    "今度は何を探すのデスカ？": "Que cherches-tu cette fois ?",
    "ふっ。\\n三種の神器だ！": "Hé hé.\\nLes Trois Trésors Sacrés !",
    "一緒に行くよ！": "Je viens avec toi !",
    "一緒に行くわ！": "Je viens avec toi !",
    "一緒に行きマス！": "Je viens avec toi !",
    "一緒に行く！": "Moi venir avec !",
    "よし！\\n行くか！": "Parfait !\\nEn route !",
    "主人公：「！」アイコン父親：「！」アイコン": "Héros : ! Père : !",
    "待ちなさい！": "Attendez une seconde !",
    "母親": "Mère",
    "わたしも行きます！\\n待つのはもうこりごり！": "Je viens aussi !\\nJ’en ai assez d’attendre !",
    "母さん！？": "Maman !?",
    "いいじゃん。\\nみんなで行こう！": "Super !\\nAllons-y tous ensemble !",
    "いいじゃない。\\nみんなで行こうよ！": "Génial !\\nAllons-y tous ensemble !",
    "いいデスネ。\\nみんなで行きマショウ！": "Parfait.\\nAllons-y tous ensemble !",
    "いいじゃん。\\nみんなで行こうぜ！": "Super !\\nOn y va tous !",
    "いいじゃない。\\nみんなで行きましょ！": "Génial !\\nAllons-y tous ensemble !",
    "あ！\\n待ってよ！！": "Hé !\\nAttendez-moi !!",
    "ア！\\n待ってクダサイ！！": "Hé !\\nAttendez-moi !!",
    "あ！\\n待てよ！！": "Hé !\\nAttendez !!",
    "あんたは『トラップ解除』を\\n使えるのかい？\\p宝箱にしかけられたトラップを解除できる\\n便利な能力じゃ。\\p宝箱のトラップを解除できれば、\\n中にアイテムが入っていることも\\pあるとかないとか…。": "Tu sais utiliser « Désamorçage » ?\\pUne aptitude pratique qui désarme\\nles pièges des coffres.\\pUne fois désarmé, on dit qu’on peut\\ntrouver un objet dedans…",
    "町人ＮＰＣ(リンの町)": "Habitant (Ville de Lin)",
    "『エナジーポイント』を知ってるかい？\\pフィールドやダンジョンなんかで、\\n黄色く光っている球体のことだよ。\\pなんでも運が良ければＨＰだけでなく、\\n特殊能力や状態異常も回復するとか。\\p回復の程度が４種類ほどあるらしいが、\\nハズレだけはさけたいところだな。": "Tu connais les « Points d’énergie » ?\\pCes sphères dorées qui brillent sur\\nla carte et dans les donjons.\\pAvec de la chance, elles soignent PV,\\naptitudes et altérations d’état.\\pIl y a 4 niveaux d’effet, mais mieux vaut\\néviter de tomber sur le mauvais !",
    "町人ＮＰＣ(港町)": "Habitant (Port)",
    "突然だが、君は\\n最近『発掘』してるかい？\\p発掘は楽しいぞ！\\nいろんなアイテムを入手できるからな。\\pお店では売ってないアイテムを\\n見つけた時なんかはたまらんね！": "Dis, tu as fait de l’« Excavation »\\nrécemment ?\\pC’est passionnant ! On trouve plein\\nd’objets introuvables en boutique !",
    "大きくなったら、もっときれいになって\\nビーナス様みたいになるんだ。": "Quand je serai grande, je serai\\naussi belle que Dame Vénus.",
    "町人ＮＰＣ(ビーナスの大都会)": "Habitant (Métropole de Vénus)",
    "この街は広い。\\pそこの店の前にある光にふれると\\n色々な場所にテレポートできて便利だ。": "Cette ville est immense.\\pTouche la lumière devant une boutique\\npour te téléporter facilement ailleurs.",
    "私はビーナス様につかえているものです。": "Je suis au service de Dame Vénus.",
    "町人ＮＰＣ(ビーナス宮殿)": "Habitant (Palais de Vénus)",
    "江戸は？": "Et Edo ?",
    "町人ＮＰＣ(城下町)": "Habitant (Ville du château)",
    "ここはさっきまで人でにぎわっていたのに\\nみんなレースを観にいってしまったよ。": "Il y avait plein de monde ici tout à l’heure,\\nmais tous sont allés voir la course.",
    "町人ＮＰＣ(レースの町)": "Habitant (Ville des courses)",
    "タイトル画面に「NewGame+」が\\n追加されました。\\p「NewGame+」ではクリアデータを\\n引きついで、遊ぶことができます。": "« NewGame+ » a été ajouté\\nà l’écran titre.\\pVous pouvez recommencer une partie\\nen conservant vos données de fin.",
}

TUTORIAL_FR: dict[str, str] = {
    "人間について": "Les Humains",
    "エスパーについて": "Les Espers",
    "モンスターについて": "Les Monstres",
    "メカについて": "Les Robots",
    "バトルについて": "Les Combats",
    "秘宝とアビリティについて": "Reliques et Aptitudes",
    "倉庫について": "L’Entrepôt",
    "ミューズについて": "Les Muses",
    "モイライについて": "Les Moires",
    "トレジャーについて": "Les Trésors",
    "冥界について": "L’Au-delà",
    "？？？？？？？？": "????????",
    "人間について、説明を聞くことができます": "Explications sur les Humains.",
    "エスパーについて、説明を聞くことができます": "Explications sur les Espers.",
    "モンスターについて、説明を聞くことができます": "Explications sur les Monstres.",
    "メカについて、説明を聞くことができます": "Explications sur les Robots.",
    "バトルについて、説明を聞くことができます": "Explications sur les combats.",
    "秘宝とアビリティについて、説明を聞くことができます": "Explications sur les Reliques et aptitudes.",
    "倉庫について、説明を聞くことができます": "Explications sur l’entrepôt.",
    "ミューズについて、説明を聞くことができます": "Explications sur les Muses.",
    "モイライについて、説明を聞くことができます": "Explications sur les Moires.",
    "トレジャーについて、説明を聞くことができます": "Explications sur les trésors.",
    "冥界について、説明を聞くことができます": "Explications sur l’au-delà.",
    "まだみることができません": "Indisponible pour le moment.",
    "とくちょうについて教えて！": "Leurs caractéristiques !",
    "武器の熟練度について教えて！": "La maîtrise des armes !",
    "特殊能力について教えて！": "Les capacités spéciales !",
    "肉食いについて教えて！": "La viande de monstre !",
    "装備について教えて！": "L’équipement des Robots !",
    "連携って何？": "C’est quoi une Chaîne ?",
    "チェーンエンカウントって何？": "Les combats en chaîne ?",
    "バトル評価って何？": "L’évaluation de combat ?",
    "秘宝について教えて！": "Les Reliques !",
    "アビリティについて教えて！": "Les aptitudes de carte !",
    "倉庫について教えて！": "L’entrepôt !",
    "ミューズについて教えて！": "Les Muses !",
    "どこに行けば会えるの？": "Où les rencontrer ?",
    "カリオペからの評価について教えて！": "L’évaluation de Calliope !",
    "ポリニアからの評価について教えて！": "L’évaluation de Polynia !",
    "メルメネからの評価について教えて！": "L’évaluation de Melmène !",
    "エウテルからの評価について教えて！": "L’évaluation d’Eutère !",
    "タレイアからの評価について教えて！": "L’évaluation de Thalie !",
    "レプシラからの評価について教えて！": "L’évaluation de Repsira !",
    "レイオーからの評価について教えて！": "L’évaluation de Leïo !",
    "アレイトからの評価について教えて！": "L’évaluation d’Erato !",
    "ウラニアからの評価について教えて！": "L’évaluation d’Uranie !",
    "運命の女神ってどんな神様？": "Qui sont les Moires ?",
    "ラケシスについて教えて！": "Parle-moi de Lachésis !",
    "クロトについて教えて！": "Parle-moi de Clotho !",
    "アトロポスについて教えて！": "Parle-moi d’Atropos !",
    "運命の糸について教えて！": "Les Fils du Destin !",
    "トレジャーについて教えて！": "Les trésors enfouis !",
    "どこにあるの？": "Où sont-ils ?",
    "亡者の闘技場について教えて！": "L’Arène des Morts !",
    "魂の暗域について教えて！": "La Zone Obscure des Âmes !",
    "人間のとくちょうについて、説明を聞くことができます": "Tout savoir sur les traits humains.",
    "人間だけが持っている「武器の熟練度」について、説明を聞くことができます": "Explications sur la maîtrise des armes.",
    "エスパーのとくちょうについて、説明を聞くことができます": "Tout savoir sur les traits esper.",
    "エスパーがおぼえる「特殊能力」について、説明を聞くことができます": "Explications sur les capacités spéciales.",
    "モンスターのとくちょうについて、説明を聞くことができます": "Tout savoir sur les traits monstre.",
    "「肉食い」によるモンスターの変化について、説明を聞くことができます": "Explications sur la transformation par la viande.",
    "メカのとくちょうについて、説明を聞くことができます": "Tout savoir sur les traits robot.",
    "メカどくとくの装備ルールについて、説明を聞くことができます": "Explications sur l’équipement des Robots.",
    "運命の女神について、説明を聞くことができます": "Tout savoir sur les Déesses du Destin.",
    "モイライと出会う方法について、説明を聞くことができます": "Comment rencontrer les Moires.",
    "ラケシスについて、説明を聞くことができます": "Qui est Lachésis ?",
    "クロトについて、説明を聞くことができます": "Qui est Clotho ?",
    "アトロポスについて、説明を聞くことができます": "Qui est Atropos ?",
    "運命の糸について、説明を聞くことができます": "Tout savoir sur les Fils du Destin.",
    "ミューズと出会う方法について、説明を聞くことができます": "Où trouver les Muses.",
    "カリオペのバトル評価ルールについて、説明を聞くことができます": "Critères d’évaluation de Calliope.",
    "ポリニアのバトル評価ルールについて、説明を聞くことができます": "Critères d’évaluation de Polynia.",
    "メルメネのバトル評価ルールについて、説明を聞くことができます": "Critères d’évaluation de Melmène.",
    "エウテルのバトル評価ルールについて、説明を聞くことができます": "Critères d’évaluation d’Eutère.",
    "タレイアのバトル評価ルールについて、説明を聞くことができます": "Critères d’évaluation de Thalie.",
    "レプシラのバトル評価ルールについて、説明を聞くことができます": "Critères d’évaluation de Repsira.",
    "レイオーのバトル評価ルールについて、説明を聞くことができます": "Critères d’évaluation de Leïo.",
    "アレイトのバトル評価ルールについて、説明を聞くことができます": "Critères d’évaluation d’Erato.",
    "ウラニアのバトル評価ルールについて、説明を聞くことができます": "Critères d’évaluation d’Uranie.",
    "連携について、説明を聞くことができます": "Explications sur les Chaînes.",
    "チェーンエンカウントについて、説明を聞くことができます": "Explications sur les combats en chaîne.",
    "バトル評価について、説明を聞くことができます": "Explications sur l’évaluation de combat.",
    "秘宝について、説明を聞くことができます": "Explications sur les Reliques.",
    "アビリティについて、説明を聞くことができます": "Explications sur les aptitudes de carte.",
    "トレジャーポイントについて、説明を聞くことができます": "Explications sur les points de trésor.",
    "亡者の闘技場について、説明を聞くことができます": "Explications sur l’Arène des Morts.",
    "魂の暗域について、説明を聞くことができます": "Explications sur la Zone Obscure des Âmes.",
    "まだ見ることができません": "Indisponible pour le moment.",
    "人間？\\p人間はバトルで使うアイテム次第で、\\nステータスを成長させることが\\pできる種族よ。\\p特殊な力は何もないけど、\\nあらゆる武器を使いこなせるわ。":
        "Les Humains ?\\pLeurs stats progressent selon les armes\\net objets utilisés en combat.\\pIls n’ont pas de pouvoir spécial, mais\\npeuvent maîtriser toutes les armes.",
    "誰しも、\\nあいちゃくのある武器はあるでしょ？\\p武器にはいくつかの種類があって、\\n同じ種類の武器を使いつづけていると、\\pあつかい方が上手になって、\\n武器の熟練度が上がっていくわ。\\p熟練度が高いと、相手に与えるダメージと\\n命中率が上がるのよ。\\pちなみに、武器の種類は、\\nヘルプで確認することができるわ。":
        "Tout le monde a son arme préférée, non ?\\pEn utilisant toujours le même type d’arme,\\nta maîtrise de ce type augmente.\\pPlus elle est élevée, plus tes dégâts\\net ta précision augmentent !\\pTu peux vérifier le type de chaque arme\\ndans l’aide.",
    "エスパー？\\pエスパーは人間同様にバトルで使う\\nアイテム次第でステータスを\\p成長させることができる種族よ。\\pただ、人間に比べて、成長しにくいわ。\\pそのかわり、突然変異的に特殊能力を\\nおぼえることができるのよ。":
        "Les Espers ?\\pComme les Humains, leurs stats montent\\nselon ce qu’ils utilisent en combat,\\pmais plus lentement.\\pEn échange, ils apprennent spontanément\\ndes capacités spéciales uniques !",
    "エスパーは４つまで「特殊能力」を\\n身につけることができるわ。\\pもし、能力に空きがなくなったら、\\n一番下にセットしている能力を忘れて、\\p新しい特殊能力をおぼえるわよ。\\pだから、忘れたくない特殊能力は\\n能力リストの上側に移動させることね。\\pちなみに、アイテムとちがって、\\n宿屋に泊まると特殊能力は回復するわ。\\pあと、エスパーには、攻撃系、防御系、\\n補助系と３種類のクラスが存在するの。\\pクラスはバトルの行動内容で変化して、\\n例えば、攻撃ばかりしていると攻撃系の\\pクラスになりやすかったりするわ。\\pクラスごとに、特殊能力を使った時の\\n効果がちがったり、\\pおぼえやすい特殊能力があるから、\\n自分のプレイスタイルに合った\\pクラスを目指すのがおすすめよ。":
        "Un Esper peut garder 4 capacités spéciales.\\pS’il n’a plus de place, la dernière de\\nla liste est oubliée pour la nouvelle.\\pPlace donc en haut celles que tu veux\\nabsolument conserver !\\pLeurs charges reviennent à l’auberge.\\pLes Espers ont aussi 3 classes :\\nAttaque, Défense et Soutien,\\nqui changent selon tes actions en combat.",
    "モンスター？\\pモンスターはバトルで倒した敵の\\n「肉」を食べることで、他のモンスターに\\p変身することができる種族よ。\\p戦って能力が成長することはないけれど、\\n変身するモンスター次第で、\\p強くなることも弱くなることもあるわ。":
        "Les Monstres ?\\pIls se transforment en mangeant la viande\\ndes ennemis vaincus en combat.\\pLeurs stats ne montent pas naturellement :\\ntout dépend de la forme choisie !",
    "モンスターは、敵の肉を食べると\\n変身することは、もう説明したわね。\\pそれじゃ、次のステップね。\\p肉はただ食べればいい、\\nってものじゃないの。\\p実は、変身するにはルールがあって、\\n自分の今の種族と\\pこれから食べる「肉」の種類とで、\\n変身するモンスターの内容が決まるのよ。\\pメニューの「肉食い図鑑」をさんこうに、\\n肉の神秘にせまってみてね。\\pあ、そうそう、「肉食い図鑑」のデータは、\\n別のぼうけんを始めたとしても、\\p残っているから、\\nがんばって図鑑の完成をめざしてみてね。":
        "La transformation dépend à la fois de\\nta race actuelle et du type de viande.\\pConsulte le Guide des viandes dans\\nle menu pour découvrir les combinaisons !\\pBonne nouvelle : le Guide est conservé\\nd’une partie à l’autre !",
    "メカ？\\pメカはちょっと特殊で、\\n「装備」したアイテムで能力が決まるの。\\p上げたい能力が高いものを\\n装備するのがコツね。":
        "Les Robots ?\\pLeurs stats dépendent entièrement de\\nleur équipement.\\pÉquipe donc les pièces offrant les bonus\\nque tu souhaites privilégier !",
    "メカは、人間やエスパーとちがって、\\n同じ種類のアイテムを\\p装備することができるの。\\pそれに、アイテムの使用回数が\\n０回になっても、\\p宿屋に泊まることで\\n回復することができるわ。\\pただ、注意してほしいことがあるの。\\pメカが、アイテムを装備したり、\\n装備しているアイテムを外すと、\\pアイテムの使用回数が半分になるわ。\\pこれはとても大事なことだから、\\nよくおぼえておいてね。\\pちなみに、「技」は装備しても\\n使用回数が半分にならないわよ。\\p最後に１つ。\\nメカは銃のあつかいが得意みたい。":
        "Contrairement aux autres, un Robot peut\\néquiper plusieurs objets du même type.\\pUne nuit à l’auberge restaure ses charges\\nmême tombées à zéro.\\pAttention : équiper ou retirer un objet\\ndivise ses charges par deux (sauf les\\ntechniques) !\\pEnfin, les Robots excellent avec les armes\\nà feu.",
    "運命の女神とは、\\n運命を司る三姉妹の神様のことよ。\\pモイライ三姉妹と呼ばれる彼女たちは、\\n糸をわり当てたり、強化したり、\\p関係をたち切ったりと、\\nそれぞれで役割がちがうみたい。":
        "Les Déesses du Destin, ou Moires,\\nsont trois sœurs aux rôles distincts :\\nattribuer, renforcer ou trancher\\nles Fils du Destin.",
    "「運命の城」に決まってるじゃない！\\pえ？\\nどうやったら行けるかですって？\\p私も行ったことがないんだけど、\\n「ミューズの園」に案内人がいるって\\p聞いたことがあるわ。\\pその子をさがして、お願いしてみたら？":
        "Au Château du Destin, évidemment !\\pOn raconte qu’un guide se trouve au\\nJardin des Muses et peut t’y mener.",
    "ラケシス様は、\\n「運命の糸」をわり当ててくれる女神様よ。\\pでも、そのためには、\\p何か特別なポイントが必要みたい…。":
        "Lachésis attribue les Fils du Destin,\\nmais il lui faut des points spéciaux…",
    "クロト様は、\\n「運命の糸」を強化してくれる女神様よ。\\pでも、そのためには、\\p何か特別なアイテムが必要みたい…。":
        "Clotho renforce les Fils du Destin,\\nmais elle demande des objets spéciaux…",
    "アトロポス様は、\\n関係をたち切ってくれる女神様よ。\\pあなたたちの関係をたち切って、\\nチーム称号をリセットしてくれるみたい。\\pでも、一度リセットした関係は\\nもとに戻らないから、\\pリセットする時は\\nちゃんと考えた方がいいわよ…\\pあと、ミューズの助けを\\nまとめて断ることもできるみたいね。":
        "Atropos tranche vos liens et réinitialise\\nvotre titre d’équipe.\\pC’est irréversible : réfléchis bien avant\\nde lui demander !\\pElle permet aussi de refuser l’aide\\ndes Muses en une seule fois.",
    "運命の糸は大事よ、\\nよーく聞いてね。\\p運命の糸は全部で８種類あるの。\\pその中の１つでも、運命の糸を持っていると、\\nバトルで連携ができるようになるわ。\\pその連携で使われた糸の種類によって、\\nあなたたちの関係が、\\p仲よくなったり、仲が悪くなったりするのよ。\\p関係は使う糸の種類によって、\\n色々と変化するから、\\p自分好みの関係をめざしてね。\\pそうそう。\\pあなたたちの関係を一言でまとめたものが、\\nチーム称号になるのよ。":
        "Il existe 8 sortes de Fils du Destin.\\nEn posséder un seul permet de déclencher\\ndes Chaînes en combat.\\pSelon le fil utilisé, vos liens s’améliorent\\nou se dégradent, ce qui détermine\\nvotre titre d’équipe !",
    "ミューズとは、人に近い存在の\\n女神様のことで何人かいるみたい。\\pミューズはあなたたちの戦い方を見て\\n気に入ったら「ＭＰ」をくれることがあるわ。\\pえ、どこにいるかですって？\\pそれは自分で探してごらんなさい。\\nというよりも、私もくわしくは知らないの…。\\pあ、そうそう。\\nミューズとは仲よくして損はないはずよ。\\p仲がよいと、\\nバトル中に助けてくれることがあるって、\\p聞いたことがあるわ。":
        "Les Muses sont des déesses proches\\ndes humains.\\pSi votre style de combat leur plaît,\\nelles vous offrent des PM !\\pEn vous liant d’amitié avec elles,\\nelles pourront même vous aider au combat.",
    "ミューズと知り合いになったのね。\\pミューズの世界に行くためには、\\n案内人につれていってもらうしかないの。\\p意外と近くにいるかもしれないから、\\n探してみてね。":
        "Tu as rencontré une Muse !\\pSeul le guide peut t’emmener dans\\nleur monde : cherche-le près de toi.",
    "素早く敵を倒すことがポイントみたい。": "Il faut vaincre les ennemis rapidement.",
    "大きなダメージを出すことがポイントみたい。": "Il faut infliger de lourds dégâts.",
    "盾や防御などで、ダメージを受けないように\\n戦うことがポイントみたい。": "Il faut limiter les dégâts subis\\ngrâce à la garde ou au bouclier.",
    "色々なことをバトルで行うのが\\nポイントみたい。": "Il faut varier ses actions en combat.",
    "弱点をついたり、敵の動きを止めてみたりと、\\nかしこく戦うことがポイントみたい。": "Il faut exploiter les faiblesses\\net entraver l’ennemi avec ruse.",
    "力や素早さが関係する武器を使ったり、\\n仲間が倒れても勝利したりすることが\\pポイントみたい。": "Il faut user d’armes de Force ou d’Agilité,\\nou vaincre malgré un allié tombé.",
    "傷ついた仲間を回復しあって\\n戦うことがポイントみたい。": "Il faut soigner ses alliés blessés.",
    "魔力が関係する能力を使って\\n戦うことがポイントみたい。": "Il faut utiliser des attaques magiques.",
    "連携率の高い連携攻撃で\\n戦うことがポイントみたい。": "Il faut réussir des Chaînes puissantes.",
    "運命の糸を手に入れたようね。\\p糸を持っている時は、バトルの画面を\\n注意して見ていてごらんなさい。\\p「連携」ができるタイミングで\\nパネルやボタンが表示されるから、\\pその時に「連携ボタン」を押すと、\\n「連携」を行うことができるわ。\\p武器で攻撃するはんいが広がったり、\\nダメージが上がったりするのよ。\\pピンチの時に使わない手はないわね！":
        "Tu as obtenu un Fil du Destin !\\pEn combat, surveille le bouton Chaîne :\\nappuie dessus quand il s’affiche pour\\naugmenter portée et dégâts !",
    "もう、外の世界を歩いてきたんだから\\nわかっているかもしれないけれど、\\p敵がたくさんいるところで、\\nバトルをする時は気をつけてね。\\p近くにいる敵もいっしょの\\nバトルに参加してくることがあるわ。":
        "Fais attention en engageant un ennemi\\nproche d’autres monstres : ils peuvent\\nrejoindre le combat en chaîne !",
    "あなたたちの戦いっぷりを、\\nミューズたちはそっと見守っているのよ。\\pそれぞれのミューズの好みの戦い方をすると\\nバトルが終わった時に\\p「ＭＰ」をくれることがあるわ。":
        "Les Muses observent vos combats.\\nAdopte leur style favori pour gagner\\ndes PM en fin de combat !",
    "秘宝？\\p世界をつくった古き神々が\\n残した遺産よ。\\p手にするだけで「アビリティ」を\\n使えるようになったり\\p「ミニマップ拡張機能」が\\n追加されたりするわ。\\pそうそう、装備することでさまざまな力を\\n上げることもできるわよ。":
        "Les Reliques ?\\pDes vestiges des anciens dieux !\\nElles débloquent des aptitudes de carte,\\naméliorent la mini-carte et augmentent\\nvos stats une fois équipées.",
    "秘宝を手に入れると\\n使えるようになるふしぎなパワーよ。\\p秘宝を手に入れたらメニューの\\n「マップアビリティ」を確認して\\p何が使えるようになったか、\\n調べることをおすすめするわ。\\pちなみに「マップアビリティ」には、\\n自分で装備して移動中に使えるものと\\p持っているだけで自動的に効果が\\n発生するものの２種類があるの。\\pだから「アビリティ」はわすれずに\\nちゃんと装備しておくようにね。\\p移動中、上画面に「Ａｂｉｌｉｔｙ」って\\nパネルが表示されている時が、\\pアビリティを使えるタイミングよ。":
        "Les aptitudes de carte viennent des Reliques.\\pCertaines s’équipent et s’utilisent via\\nle panneau Aptitude ; d’autres agissent\\nautomatiquement tant qu’elles sont\\nen votre possession.",
    "トレジャーについてたずねてくるってことは\\n「発掘」できるようになったのね！\\p何かあやしいなって思った場所は、\\n「発掘」をセットして近くによって\\p調べることをおすすめするわ。\\p上画面の右上の方にパネルが表示されたら\\n近くに何かうまっているにちがいないから、\\p発掘してみてね。\\p中には、ミューズが大好きな物が\\n手に入ることもあるみたい。":
        "Tu peux maintenant « Excaver » !\\pÉquipe l’aptitude et approche des lieux\\nsuspects : si le panneau s’affiche,\\ncreuse pour déterrer des trésors\\nou des cadeaux pour les Muses !",
    "世界の各地にうまっているわ。\\p便利な「ミニマップ拡張機能」が\\n手に入ったら、気付かずに\\p通りすぎている場所がないか\\n前の世界ものぞいてみることを\\pおすすめするわ。":
        "Les trésors sont enfouis partout.\\nAvec la mini-carte améliorée, retourne\\nvérifier les mondes déjà visités !",
    "とっても食いしんぼうで、\\nぽっちゃりした子を\\p宿屋で見かけない？\\p今は使わないけど、捨てたくない\\nってものを預かってくれるわ。":
        "Tu as vu ce gluant dodu à l’auberge ?\\nIl garde gratuitement les objets\\nque tu ne veux pas jeter !",
    "亡者の闘技場のうわさを聞きつけてくる\\nってことは、大分強くなったようね。\\pあなたたちが、今までに倒した敵の魂と\\nお友達といっしょに\\p戦うことができるのよ！\\pただし、以前より強くなったやつら\\nばかりよ、気をつけて。":
        "À l’Arène des Morts, tu peux affronter\\nles âmes des boss vaincus avec tes amis !\\pAttention, ils sont bien plus forts\\nque la première fois !",
    "魂の暗域？\\pついに行く資格を手に入れたのね、\\nすごいわ。\\p私がアドバイスできることはないわ。\\pどんな敵が待ちかまえているのかは、\\nあなたたち自身でたしかめてきて。":
        "La Zone Obscure des Âmes ?\\pTu as enfin gagné le droit d’y entrer !\\nVa découvrir par toi-même les épreuves\\nqui t’y attendent.",
}

WORLD_002_FR: dict[str, str] = {
    "-": "-",
    "ここは砂漠の町。\\nならず者の天国さ。": "Voici la Ville du Désert.\\nUn vrai paradis pour les bandits.",
    "砂漠の町町人NPC": "Habitant (Ville du Désert)",
    "アシュラ様の塔は、\\nいつも砂嵐にかくされている。": "La Tour d’Ashura est toujours\\ncachée dans la tempête de sable.",
    "アシュラ様は\\n秘宝の力で新しい神となって、\\pこの世界を支配している。": "Grâce aux Reliques, le seigneur Ashura\\nest devenu un dieu et règne sur ce monde.",
    "アシュラ様は\\n最強の秘宝を手に入れ、\\p他の世界を征服して\\n唯一の神になろうとしている。": "Ashura veut les Reliques ultimes pour\\nconquérir les autres mondes et devenir\\nle dieu unique.",
    "アシュラ様の塔は西の砂嵐の中さ。\\n誰にも言うなよ。": "La Tour d’Ashura est dans la tempête\\nà l’ouest. Mais ne le répète à personne !",
    "砂漠の町（ＰＵＢ）町人NPC": "Habitant (Bar du désert)",
    "アシュラ様の塔は東の砂嵐の中さ。\\nまちがいなし！": "La Tour d’Ashura est dans la tempête\\nà l’est, c’est sûr et certain !",
    "アシュラ様の塔は南の砂嵐の中さ。\\nこれで決まり！": "La Tour d’Ashura est dans la tempête\\nau sud, point final !",
    "となりの世界には巨人が住んでいた\\nって言うけど、今はもういないらしい。": "Des géants vivaient dans le monde voisin,\\nmais il paraît qu’il n’en reste plus.",
    "いらっしゃい。\\p１ぱい１０ケロだよ。\\n飲むかい？": "Bienvenue !\\pUn verre coûte 10 Kero.\\nTu en veux un ?",
    "砂漠の町（PUBのマスター）町人NPC": "Patron du bar (Désert)",
    "砂嵐の中で黒い塔の影を見たぞ。\\nあれがアシュラの塔かも…\\p町の西にサボテンがある。\\nそこからサボテンをたどっていけばいい。\\p最後のサボテンの近くに塔はある。": "J’ai vu l’ombre d’une tour noire dans\\nla tempête : c’est sans doute celle d’Ashura.\\pÀ l’ouest de la ville, suis les cactus\\njusqu’au dernier !",
    "あ、そう。": "Ah, d’accord.",
    "１匹のゴブリンが、\\n秘宝の力で頭３つに腕４本の\\p怪物に変身した。\\pそれがアシュラ様だ。": "Un simple gobelin a utilisé les Reliques\\npour devenir un monstre à 3 têtes et 4 bras.\\pC’est lui, le seigneur Ashura.",
    "アシュラの町町人NPC": "Habitant (Ville d’Ashura)",
    "よくここまでたどりついたな。\\p誰かが塔の場所を\\nちくったんじゃなかろうな。": "Bien joué d’être arrivé jusqu’ici.\\nQuelqu’un aurait-il vendu la mèche ?",
    "ガーディアンのスパイを見かけたら\\n知らせくれ。\\pムチを持ったキザなおっさんだ。": "Si tu vois un espion des Gardiens,\\npréviens-moi.",
    "ガーディアンのスパイを見かけたら\\n知らせてくれ。\\pムチを持ったキザなおっさんだ。": "Préviens-moi si tu vois un espion\\ndes Gardiens : un frimeur avec un fouet.",
    "アシュラ様をねらって、\\nスパイが塔にしのびこんだが\\pつかまったぜ。": "Un espion a infiltré la tour pour\\nabattre Ashura, mais il s’est fait pincer !",
    "むむっ、何やつ！": "Hmm, qui va là !",
    "アシュラの塔５Ｆぼくじん": "Golem de bois (Tour 5F)",
    "！マーク": "!",
    "やあ、ありがとう。\\n助かったよ！\\pわたしは…そうだな…\\p『覆面』とでも呼んでくれ。": "Merci, vous m’avez sauvé !\\pMoi ? Disons… appelez-moi « Masqué ».",
    "覆面": "Masqué",
    "！マーク×２": "!!",
    "アシュラを倒しにここに来たんだが、\\nこのザマだ。\\p君らも同じ目的のようだな。\\nここは一つ、手を組もうじゃないか！": "Je venais vaincre Ashura, et me voilà\\ndans ce pétrin…\\pNous avons le même but :\\nallions nos forces !",
    "おおっ、\\nこんなところにわたしの装備が！\\pこれで戦えるぞ！": "Oh ! Mon équipement était caché ici !\\nJe peux combattre maintenant !",
    "セリフ前に！マーク": "!",
    "のこのこ死にに来るとは、\\nワシの作戦通りだ。\\p今ごろ、部下たちがミクロ化し、\\nカイの体内に入りこんでおるわ。": "Vous courez à votre perte, comme prévu.\\pMes sbires se sont déjà miniaturisés\\npour infiltrer le corps de Kai !",
    "アシュラ": "Ashura",
    "カイに何をした？！": "Qu’as-tu fait à Kai ?!",
    "カイに何をしたの？！": "Qu’as-tu fait à Kai ?!",
    "カイに何をしマシタ？！": "Qu’as-tu fait à Kai ?!",
    "主人公": "Héros",
    "カイの魔力の源は、生まれた時から\\n体内に宿していた秘宝にある。": "La magie de Kai vient des Reliques\\nqu’elle porte en elle depuis sa naissance.",
    "秘宝をうばい、弱ったカイも死ぬ。\\nまさに一石二鳥。\\pいや、お前たちの秘宝も\\n手に入るから一石三鳥か。": "En les volant, Kai mourra.\\nD’une pierre deux coups… non, trois,\\navec les vôtres !",
    "何をー、ゆるさーん！": "Quoi ?! Je ne te le pardonnerai pas !",
    "なんですってー、ゆるせない！": "Quoi ?! C’est impardonnable !",
    "何をー、ゆるしまセーン！": "Quoi ?! C’est impardonnable !",
    "くはっ、そんな…バカなっ…\\nいやだー、死にたくないー…\\pぐあーっ！": "Arrgh… impossible…\\nJe ne veux pas mourir…\\pGah !",
    "ふむ。どうやらこれで\\n下に降りることができるみたいだな。": "Hmm. On dirait que cela permet\\nde descendre.",
    "ふむ。\\p目的も果たしたし、\\nここで別れよう。": "Hmm.\\pMa mission est accomplie.\\nNos chemins se séparent ici.",
    "カイが心配だ。\\pカイのところへ戻ろう！": "Je m’inquiète pour Kai.\\pRetournons vite auprès d’elle !",
    "カイが心配ね。\\pカイのところへ戻ろう！": "Je m’inquiète pour Kai.\\pRetournons auprès d’elle !",
    "カイが心配デス。\\pカイのところへ戻りマショウ！": "Je m’inquiète pour Kai.\\pRetournons auprès d’elle !",
    "カイが心配ね。\\pカイのところへ戻りましょう！": "Je m’inquiète pour Kai.\\pRetournons auprès d’elle !",
    "大変だ。\\nカイ様が寝こんでしまわれた。": "C’est terrible !\\nKai s’est effondrée !",
    "イシスの神殿町人ＮＰＣ": "Habitant (Temple d’Isis)",
    "もう、おしまいだー！": "C’est la fin… !",
    "た、大変だ！\\pカイ様の体に、アシュラの魔力で\\nミクロ化した魔物たちが、入りこんだ！": "Terrible ! Des monstres miniaturisés\\npar Ashura sont entrés dans le corps de Kai !",
    "カイ様の体の中の秘宝が\\n外に出ようとしている！\\p早く秘宝を取り出さないと\\n命があぶない！": "Les Reliques dans le corps de Kai\\ntentent d’en sortir !\\pSa vie est en danger si nous ne les\\nrécupérons pas vite !",
    "カイ、しっかりしろ！！": "Kai, tiens bon !!",
    "カイ、しっかりして！！": "Kai, tiens bon !!",
    "カイ、しっかりしてクダサイ！！": "Kai, tiens bon !!",
    "…": "…",
    "カイ": "Kai",
    "体の中に入るには\\nミクロ化するしかありません！\\p巨人族がミクロ化の方法を\\n知っているといいます。": "Il faut se miniaturiser pour entrer\\ndans son corps !\\pOn dit que les géants savent comment faire.",
    "イシスの神殿町人ＮＰＣ（妖精）": "Fée (Temple d’Isis)",
    "そうだ！\\pカイ様が、これをあなたたちに渡せと。": "Ah ! Kai m’a demandé\\nde vous remettre ceci.",
    "巨人族からミクロ化の方法を\\n手に入れて、カイ様を救って！": "Trouvez le moyen de rétrécir auprès\\ndes géants et sauvez Kai !",
    "なんだ！\\nてめぇ！！": "Hein ?\\nTu cherches la bagarre !?",
    "砂漠の町町人NPC（エンカウント用）": "Habitant (Désert - combat)",
    "ところで、君らは\\n『リミットドライブ』を知っているか？": "Au fait, connaissez-vous la\\n« Rupture de limite » ?",
    "リミットドライブとは、\\nバトルでピンチになると\\p発動することがある力のことだ。\\nたくさんの敵に囲まれた時ほど\\p発動しやすいぞ！": "Elle s’active parfois quand vous êtes\\nen danger en combat, surtout face\\nà de nombreux ennemis !",
    "防御力が一時的にアップしたり、\\n連携攻撃が発生しやすくなり、\\pいつも以上の力で戦うことができるぞ！": "Elle augmente la Défense et facilite\\nles Chaînes pour renverser la situation !",
    "どうやら、この上の階に\\nアシュラがいるようだ。": "Ashura semble nous attendre\\nà l’étage au-dessus.",
    "うわっ！\\nならず者がおそってきたぞ！！": "Aïe !\\nDes bandits attaquent !!",
    "うわっ！\\nならず者がおそってきたわ！！": "Aïe !\\nDes bandits attaquent !!",
    "うわっ！\\nならず者がおそってきマシタ！！": "Aïe !\\nDes bandits attaquent !!",
    "うわっ！\\nならず者がおそってきた！！": "Aïe !\\nDes bandits attaquent !!",
    "うわっ！\\nならず者がおそってきたわよ！！": "Aïe !\\nDes bandits attaquent !!",
    "砂漠の町町人NPC(バトルありキャラ）接触時ＰＣ": "Habitant (Désert - contact)",
    "秘宝『素早さのマギ』を手に入れた！": "Relique « Magi Agilité » obtenue !",
    "秘宝『魔力のマギ』を手に入れた！": "Relique « Magi Magie » obtenue !",
    "秘宝『氷のマギ』を手に入れた！": "Relique « Magi Glace » obtenue !",
    "秘宝『稲妻のマギ』を手に入れた！": "Relique « Magi Foudre » obtenue !",
    "秘宝『毒のマギ』を手に入れた！": "Relique « Magi Poison » obtenue !",
    "秘宝『奇跡の羅針盤』を手に入れた！": "Relique « Boussole miracle » obtenue !",
    "秘宝『防御のマギ』を手に入れた！": "Relique « Magi Défense » obtenue !",
    "ケロがたりない…": "Pas assez de Kero…",
}

MAPS = {
    "data/msg/SUBEVENT12.mst": SUBEVENT12_FR,
    "data/msg/world_014.mst": WORLD_014_FR,
    "data/msg/tutorial.mst": TUTORIAL_FR,
    "data/msg/world_002.mst": WORLD_002_FR,
}


def main():
    p = TR_DIR / "dmst.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    cnt = 0
    missing = []
    for e in d["entries"]:
        sf = e["source_file"]
        if sf not in MAPS:
            continue
        if e["translation_status"] != "untranslated":
            continue
        ja = e["ja"]
        if ja == "-":
            e["fr"] = "-"
            e["translation_status"] = "translated"
            e["validation_status"] = "auto_ok"
            cnt += 1
        elif ja in MAPS[sf]:
            e["fr"] = MAPS[sf][ja]
            e["translation_status"] = "translated"
            e["validation_status"] = "auto_ok"
            cnt += 1
        else:
            missing.append((e["id"], ja))
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Alpha 12 DMST updated: +{cnt}, missing={len(missing)}")
    if missing:
        for eid, ja in missing[:10]:
            print("  MISSING:", eid, repr(ja))
        sys.exit(1)

    de = json.loads((TR_DIR / "exec_strings.json").read_text(encoding="utf-8"))
    out_rom = ROOT / "work/build/saga2_fr_alpha12.nds"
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
    (ROOT / "reports/build_alpha12.json").write_text(json.dumps(rep, indent=2, ensure_ascii=False), encoding="utf-8")
    patch_rep = make_patch.make_and_verify_patch(
        ROOT / "work/roms/saga2_jp.nds", out_rom, ROOT / "patches/saga2_fr_alpha12.xdelta", make_patch.find_xdelta()
    )
    (ROOT / "reports/patch_saga2_fr_alpha12.json").write_text(json.dumps(patch_rep, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"ROM: {out_rom} ({rep['output_size']}B, SHA256={rep['output_sha256']})")
    print(f"Replaced files: {rep['replaced_files_count']} | Replaced structured strings: {rep['replaced_strings_count']}")
    print(f"PATCH: {patch_rep['patch_file']} ({patch_rep['patch_size']}B, verified={patch_rep['verified_exact']})")


if __name__ == "__main__":
    main()
