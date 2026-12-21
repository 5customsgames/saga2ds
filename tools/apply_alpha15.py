"""Apply Alpha 15: world_007.mst (411) and world_013.mst (413) — Venus' World & the Ending!"""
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

WORLD_007_FR: dict[str, str] = {
    "-": "-",
    "外のきたない世界から街を\\n守るために壁がある。\\pおかげで、この街は天国のようだ。": "Ces murs protègent la ville du monde\\nsale à l’extérieur. Un vrai paradis !",
    "町人NPC": "Habitant",
    "どうも最近、地震が多い…": "Il y a beaucoup de séismes ces temps-ci…",
    "ほら！\\nまただ！\\pお、お助けー。": "Regardez ! Encore un !\\nÀ l’aide !",
    "ふう、おさまったか…": "Ouf, ça s’est calmé…",
    "壁の外にはきたならしい村があって\\nそこにきたならしい連中が\\p住んでるらしいね。": "Au-delà des murs se trouve un village\\nmisérable peuplé de gens infects.",
    "美しい者だけが\\nこの街に住むことができるのよ。\\p見て、見て！\\n美しいでしょう？": "Seuls les beaux êtres peuvent vivre ici.\\nRegarde comme je suis belle !",
    "あなたは飲みすぎになられますか？": "Craignez-vous de trop boire ?",
    "町人NPC（PUBのマスター）": "Patron du bar",
    "飲みすぎる方には、\\n飲ませるわけにはいきません！": "Je ne sers pas ceux qui dépassent\\nleur limite !",
    "それはけっこう。": "Très bien.",
    "あのみにくいアシュラを倒したそうね！\\nうれしいわ！": "Vous avez donc vaincu cet ignoble Ashura !\\nQuelle joie !",
    "ビーナス": "Vénus",
    "ビーナス：「♪」アイコン": "Vénus",
    "あなた方がこの世界に\\n滞在するのをゆるしましょう。": "Je vous autorise à séjourner\\ndans mon monde.",
    "ただ、ここには秘宝は\\nもうないと思うけど…うふふふ。": "Mais je crois bien qu’il n’y a plus\\nde Relique ici… oh ho ho !",
    "この街はすべてが\\n美しいでしょう？\\pこの世にみにくい物など\\n必要ありませんからね。": "Tout est si beau dans cette ville,\\nn’est-ce pas ? La laideur n’y a\\npas sa place.",
    "…ああ…アントニー…": "… Ah… Anthony…",
    "オリビア": "Olivia",
    "どうして泣いているの？": "Pourquoi pleures-tu ?",
    "どうして泣いているのデスカ？": "Pourquoi pleurez-vous ?",
    "どうして泣いているんだ？": "Pourquoi pleures-tu ?",
    "仲間３": "Allié 3",
    "あ、なんでもないんです…": "Ah, ce n’est rien…",
    "そう言わずに。\\n力になれるかも。": "Dis-nous tout, on peut peut-être t’aider.",
    "そう言わずに。\\n力になれるかもしれないデス。": "Parlez-nous, nous pourrons peut-être aider.",
    "幼なじみのアントニーが、\\n街を追放されてしまいました。\\p熱病で足が不自由になったからなんです。\\p…アントニー…": "Mon ami d’enfance, Anthony, a été banni\\nparce qu’une fièvre l’a laissé boiteux…\\p… Anthony…",
    "足が不自由だと街を追放か……\\nけっこうひどいな、ビーナスも。": "Banni pour une jambe boiteuse…\\nVénus est vraiment cruelle.",
    "足が不自由だと街を追放……\\nけっこうひどいわね、ビーナスも。": "Banni pour une jambe boiteuse…\\nVénus est vraiment cruelle.",
    "足が不自由だと街を追放デスカ……\\nけっこうひどいデスネ、ビーナスも。": "Banni pour une jambe boiteuse…\\nVénus est bien cruelle.",
    "足が不自由だと街を追放ね……\\nけっこうひどいわね、ビーナスも。": "Banni pour une jambe boiteuse…\\nVénus est vraiment cruelle.",
    "ふふ。\\nおれがオリビアと結婚するんだ。\\pアントニーには悪いが、\\nこれも運命ってやつだ。": "Hé hé, c’est moi qui épouserai Olivia.\\nTant pis pour Anthony, c’est le destin !",
    "ユリウス": "Julius",
    "ビーナス様のおゆるしがない者は\\n通さんぞ！": "Nul ne passe sans l’autorisation\\nde Dame Vénus !",
    "門番": "Garde",
    "ビーナス様のおゆるしが出ておる！\\n通ってよろしい！": "Dame Vénus vous l’autorise !\\nVous pouvez passer !",
    "足が不自由になって、\\n壁の中から追放されたんです。\\pでも、壁の中の見せかけだけの世界より\\nここの方がすばらしい！": "J’ai été banni à cause de ma jambe,\\nmais vivre ici est bien mieux que\\ndans cette ville artificielle !",
    "アントニー": "Anthony",
    "ただ、壁の中にいるオリビアに\\n会えないことだけが……\\p秘宝の力でもあれば、ぼくも戦えるのに。": "Mon seul regret est de ne plus voir Olivia…\\nAvec une Relique, je pourrais me battre !",
    "秘宝の力に頼るのはよくないよ。": "Il ne faut pas compter sur les Reliques.",
    "秘宝の力に頼るのはよくないわ。": "Il ne faut pas compter sur les Reliques.",
    "秘宝の力に頼るのはよくないデス。": "Il ne faut pas dépendre des Reliques.",
    "秘宝の力に頼るのはよくないぞ。": "Ne compte pas sur les Reliques.",
    "秘宝の力に頼るのはよくないわよ。": "Il ne faut pas compter sur les Reliques.",
    "主人公": "Héros",
    "秘宝の力に目がくらんだ悪人たちを\\nたくさん見てきた。": "Nous avons vu tant d’âmes corrompues\\npar le pouvoir des Reliques.",
    "秘宝の力に目がくらんだ悪人たちを\\nたくさん見てきたわ。": "Nous avons vu tant d’âmes corrompues\\npar le pouvoir des Reliques.",
    "秘宝の力に目がくらんだ悪人たちを\\nたくさん見てきマシタ。": "Nous avons vu tant d’âmes corrompues\\npar le pouvoir des Reliques.",
    "夢ですよ。\\nそんな物手に入りっこない。": "Ce n’est qu’un rêve, je n’en trouverai jamais.",
    "でも、下水道は古き神々の遺跡だと\\nいう話を聞いたことがあります。": "Mais on dit que les égouts abritent\\ndes ruines des anciens dieux.",
    "この村の北に\\n古き神々の遺跡があったが\\p地震でくずれちまった。": "Il y avait des ruines au nord,\\nmais un séisme les a détruites.",
    "壁の中でビーナスの言いなりに\\nなるより、ここで自由に生きる方が、\\pずっとすばらしい。": "Vivre libre ici vaut mille fois mieux\\nqu’obéir à Vénus derrière ses murs.",
    "アントニーは足が不自由なのに、\\nよくやっているよ。": "Malgré sa jambe, Anthony ne se laisse\\njamais abattre !",
    "壁の北側に下水道の入口があるんだ。": "L’entrée des égouts se trouve\\nau nord du mur.",
    "やつら、きたない物を下水道で\\n外に捨てるんだ。\\pまだ使える物とか、\\nけっこうあるのにな。": "Ils jettent tout dans les égouts,\\nmême des objets encore très utiles !",
    "『下水道のカギ』を手に入れた！": "« Clé des égouts » obtenue !",
    "システムメッセージ": "Système",
    "扉が開く！": "La porte s’ouvre !",
    "下水に秘宝が！？\\pふん！\\nどうせにせものよ！": "Une Relique dans les égouts ?\\nBah, sûrement une contrefaçon !",
    "ビーナス様の命令でユリウスと\\n結婚しなければならないのです…": "Sur ordre de Dame Vénus,\\nje dois épouser Julius…",
    "オリビア：「！」アイコン": "!",
    "キャー。": "Aïe !",
    "うわーっ、地震だ！\\nこれはでかいぞ！！": "Ouah ! Un énorme séisme !!",
    "きゃーっ、地震よ！\\nこれは大きいわ！！": "Aïe ! Un énorme séisme !!",
    "うわーっ、地震デス！\\nこれは大きいデス！！": "Alerte ! Séisme de forte amplitude !!",
    "主人公：「！」アイコン仲間３：「！」アイコン": "!",
    "アントニーのことが好きなら\\nここから逃げればいい。": "Si tu aimes Anthony, fuis loin d’ici.",
    "アントニーのことが好きなら\\nここから逃げればいいよ。": "Si tu aimes Anthony, fuis loin d’ici.",
    "アントニーのことが好きなら\\nここから逃げればいいのデスヨ。": "Si vous aimez Anthony, fuyez !",
    "アントニーのことが好きなら\\nここから逃げればいいわ。": "Si tu aimes Anthony, fuis loin d’ici.",
    "でも、ビーナス様には\\nさからえません。\\pそれに、壁の外はこわいし……": "Mais je ne peux désobéir à Vénus…\\net j’ai peur de l’extérieur…",
    "遺跡のあとに火山ができたらしいわね。\\n秘宝が見つかるかしら……": "Un volcan est apparu sur les ruines…\\ny aurait-il une Relique dedans ?",
    "そんな！\\nオリビアがユリウスと結婚だなんて…": "Non ! Olivia qui épouse Julius…",
    "見逃してください！": "Je vous en prie, épargnez-moi !",
    "あっ！\\n力のマギが１個盗まれたぞ！": "Oh ! Un Magi Force a été volé !",
    "あっ！\\n力のマギが１個盗まれたわ！": "Oh ! Un Magi Force a été volé !",
    "アッ！\\n力のマギが１個盗まれマシタ！": "Oh ! Un Magi Force a été volé !",
    "ビーナス様の立ち会いにより、\\n宮殿でまもなく結婚式がはじまる。\\p結婚式場は宮殿の西側にあるぞ。": "Le mariage aura lieu dans l’aile ouest\\ndu palais, sous le regard de Vénus.",
    "これからオリビアとユリウスの結婚式です。\\n出席していきなさい。": "La cérémonie d’Olivia et Julius\\nva commencer. Prenez place.",
    "オリビア。\\pなんじはこの男ユリウスを夫とし、\\nしょうがい愛することを誓いますか？": "Olivia, jurez-vous d’aimer Julius\\npour le reste de votre vie ?",
    "…ビーナス様、わたし…": "… Dame Vénus, je…",
    "オリビア！\\n誓いますね？": "Olivia ! Vous le jurez ?",
    "…は…は": "… O-oui…",
    "オーリービーアーー！！": "O-LI-VI-A !!",
    "アントニー！！": "Anthony !!",
    "ビーナス！\\nこの秘宝の力でお前を倒してやる！": "Vénus ! Avec cette Relique,\\nje vais te vaincre !",
    "ほう\\nまだ秘宝があったとは…\\pしかしお前のような虫けらが\\nナイフ一つで何ができる？": "Oh, encore une Relique ?\\nMais que peux-tu faire avec un couteau ?",
    "ア、アントニー…": "A-Anthony…",
    "お前ごときが、このわたしに指一本でも\\nふれることができると思っていたのか。\\pバカめ。": "Tu osais croire pouvoir me toucher ?\\nPathétique imbécile.",
    "お願いです、ビーナス様。\\nこの人をゆるしてやってください。\\pわたしは、ユリウスと結婚します。\\nですから、どうかおゆるしを！！": "Pitié, Dame Vénus ! Épargnez-le !\\nJ’épouserai Julius, je vous le jure !",
    "オリビア。\\nあなたはわたしに指図するつもりですか。\\pこの男を助けろ、と。": "Olivia, osez-vous me donner des ordres ?",
    "そんな、ビーナス様！\\nただ、わたしは……お願いです。\\pおゆるしを……": "Non, je vous supplie juste de lui\\nlaisser la vie…",
    "だめです！\\nそこをおどき！": "Jamais ! Écartez-vous !",
    "…………いやです！\\n今はっきりわかりました。\\pわたし、アントニーを愛しています。\\nもう何もこわくありません！！\\pここを出て壁の外へ行きます。": "… Non ! Je comprends enfin !\\nJ’aime Anthony, je n’ai plus peur !\\nJe pars vivre hors des murs !",
    "そんなことはゆるしません！": "Jamais je ne le permettrai !",
    "それでは、こうすれば！": "Alors voilà !",
    "アントニー：「！」アイコンビーナス：「！」アイコンユリウス：「！」アイコン": "!",
    "さあ、これでわたしは\\nここにはいられません。\\p壁の外へ追放してください！": "Maintenant je ne suis plus digne d’ici !\\nBannissez-moi hors des murs !",
    "なんということを！！\\p美を破壊するとは、\\nわたしに対するうらぎりです！\\pゆるせません！！": "Quelle horreur ! Détruire la beauté\\nest une trahison impardonnable !!",
    "そこまでだ！！\\nビーナスさんよ、やりすぎだぜ。": "Ça suffit, Vénus !\\nTu vas beaucoup trop loin !",
    "そこまでよ！！\\nビーナス、やりすぎよ。": "Ça suffit, Vénus !\\nTu vas beaucoup trop loin !",
    "そこまでデス！！\\nビーナスサン、やりすぎデス。": "Ça suffit, Vénus !\\nVous allez trop loin !",
    "そこまでだ！！\\nビーナス、やりすぎだよ。": "Ça suffit, Vénus !\\nTu vas trop loin !",
    "そこまでだ！！\\nビーナスさんよ、やりすぎだ。": "Assez, Vénus ! Trop loin !",
    "おい、大丈夫か？\\n勇気があるよ、あんた。": "Ça va ? Tu es vraiment courageuse !",
    "ねえ、大丈夫？\\n勇気があるわ、あなた。": "Ça va ? Quel courage !",
    "アノ、大丈夫デスカ？\\n勇気がありますヨ、アナタ。": "Ça va ? Vous avez un grand courage !",
    "あの、大丈夫ですか？\\n勇気があるよ、キミ。": "Ça va ? Quel courage !",
    "ねえ、大丈夫？\\n勇気があるわね、あなた。": "Ça va ? Quel courage !",
    "すみません…": "Merci… désolée…",
    "秘宝は返してもらうよ。": "On va reprendre notre Relique.",
    "秘宝は返してもらいマス。": "Rendez-nous notre Relique.",
    "秘宝は返してもらう。": "Rendre Relique maintenant.",
    "秘宝は返してもらうわね。": "Rends-nous notre Relique.",
    "ひー。": "Aïe !",
    "この先はオレたちにまかせな！": "Laissez-nous la suite !",
    "この先はわたしたちにまかせて！": "Laissez-nous la suite !",
    "この先はワタクシたちに\\nまかせてクダサイ！": "Laissez-nous la suite !",
    "この先はボクたちにまかせな！": "Laissez-nous faire !",
    "この先はおれたちにまかせろ！": "Nous nous en occuper !",
    "この先はワタシたちにまかせて！": "Laissez-nous faire !",
    "あなた方は？": "Qui êtes-vous ?",
    "悪いようにはしないよ。": "On ne te veut pas de mal.",
    "悪いようにはしないわ。": "On ne te veut pas de mal.",
    "悪いようにはしマセンヨ。": "Nous ne voulons que justice.",
    "悪いようにはしない。": "On s’occupe d’elle.",
    "お前たちまでわたしにさからうのか！": "Vous osez vous dresser contre moi ?!",
    "今のあんたが一番みにくいぜ！": "C’est toi la plus laide ici !",
    "今のあなたが一番みにくいわ！": "C’est toi la plus laide ici !",
    "今のアナタが一番みにくいデス！": "Vous êtes la plus laide !",
    "かたづいたな。": "Voilà qui est réglé.",
    "かたづいたわね。": "Voilà qui est réglé.",
    "かたづきマシタネ。": "Voilà qui est réglé.",
    "あの二人は…": "Et eux deux…",
    "あの二人ハ…": "Et eux deux…",
    "アントニー…": "Anthony…",
    "オリビア…": "Olivia…",
    "あ、あのー…": "E-euh…",
    "ユリウス！\\nお前！！": "Julius ! Toi !!",
    "すまないアントニー、ゆるしてくれ！": "Pardon Anthony, je t’en prie !",
    "わかってるよ。\\pビーナスの命令だ、\\n仕方ないさ。": "Je comprends, c’était l’ordre\\nde Vénus.",
    "アントニー…ありがとう。\\pオリビア！\\nごめん！！": "Merci Anthony… Olivia, pardon !!",
    "いいのよ！": "Ce n’est rien !",
    "でも、そのひたいの傷は…": "Mais cette cicatrice sur ton front…",
    "大丈夫。\\nこれは今日という日の記念よ。\\pこの傷を見るたび、\\nきっとこの日を思い出すの。\\pわたしの一番大切なものを\\n教えてくれた日を。": "Elle me rappellera toujours ce jour\\noù j’ai compris ce qui compte vraiment.",
    "…": "…",
    "それより、ユリウス！\\pあなたのことをいつも\\n見つめていた女の子がいたのよ！": "Au fait Julius ! Une fille t’observe\\ntoujours en secret !",
    "お！\\n誰だよ、それは？\\pユリウスはもてるからなー！": "Oh ? Qui est-ce ?\\nSacré Julius !",
    "向こうで話しましょう！": "Je te le dirai plus tard !",
    "ありがとう…": "Merci…",
    "どうもありがとう！": "Merci infiniment !",
    "いいなー、ああいうの。": "C’est beau à voir, pas vrai ?",
    "いいわねー、ああいうの。": "C’est beau à voir, pas vrai ?",
    "いいデスネー、ああいうノ。": "Quelle belle scène !",
    "いいな、ああいうの。": "Belle histoire.",
    "さあ、次へ行こう！": "En route pour le monde suivant !",
    "さあ、次へ行きマショウ！": "En route pour le monde suivant !",
    "さあ、次へ行くぞ！": "Aller monde suivant !",
    "さあ、次へ行きましょ！": "En route pour le monde suivant !",
    "おのれ…\\nわたしの美は永遠よーーー！！": "Maudits… ma beauté est éternelle !!",
    "これをお返しします。": "Je vous rends ceci.",
    "こんにちは。": "Bonjour.",
    "あれ、オリビアがいるぞ。": "Tiens, voilà Olivia.",
    "あれ、オリビアがいるわ。": "Tiens, voilà Olivia.",
    "アレ、オリビアがイマス。": "Tiens, voici Olivia.",
    "あれ、オリビアがいる。": "Tiens, Olivia là.",
    "あら、オリビアがいるわ。": "Oh, voilà Olivia.",
    "どこに行きますか？": "Où voulez-vous aller ?",
    "ポータル": "Portail",
    "わかりました。": "Compris.",
    "秘宝『イージスの盾』を手に入れた！": "Relique « Égide » obtenue !",
    "秘宝『魔力のマギ』を手に入れた！": "Relique « Magi Magie » obtenue !",
    "秘宝『防御のマギ』を手に入れた！": "Relique « Magi Défense » obtenue !",
    "秘宝『氷のマギ』を手に入れた！": "Relique « Magi Glace » obtenue !",
    "秘宝『稲妻のマギ』を手に入れた！": "Relique « Magi Foudre » obtenue !",
    "秘宝『毒のマギ』を手に入れた！": "Relique « Magi Poison » obtenue !",
    "秘宝『力のマギ』を手に入れた！": "Relique « Magi Force » obtenue !",
    "秘宝さえ手に入れば…": "Si seulement j’avais une Relique…",
    "ここはゴミ捨て場。\\n立ち入り禁止だ。": "C’est une décharge.\\nEntrée interdite.",
    "門番・宮殿内": "Garde du palais",
}

WORLD_013_FR: dict[str, str] = {
    "-": "-",
    "アポロン！\\nその秘宝は使うな！\\p危険すぎる。": "Apollon ! N’utilise pas ces Reliques !\\nC’est bien trop dangereux !",
    "父親": "Père",
    "大佐！\\n生きていたのか！": "Colonel ! Vous êtes vivant !",
    "アポロン": "Apollon",
    "しぶといやつだな。": "Vous avez la vie dure.",
    "アポロン、その秘宝は\\n何が起こるかわからん。\\pお前のためだ、やめるんだ。": "Personne ne sait ce qu’elles feront.\\nPour ton bien, arrête !",
    "わたしのためだ？": "Pour mon bien ?",
    "君には昔、聖杯の件で\\nだまされたからな。\\pその手はくわんぞ。": "Vous m’avez déjà dupé pour le Graal !\\nJe ne tomberai plus dans le piège !",
    "それに、もうおそい！\\n秘宝は使い終わったあとだ。": "Et puis il est trop tard :\\nje les ai déjà activées !",
    "さあ、これから効果があらわれる。": "Le pouvoir va se réveiller\\nd’un instant à l’autre !",
    "それじゃ、\\nその前にお前を倒す！": "Alors on va t’arrêter avant !",
    "それじゃ、\\nその前にあんたを倒すわ！": "Alors on va t’arrêter avant !",
    "それでは、\\nその前にアナタを倒しマス！": "Alors nous vous arrêterons avant !",
    "それじゃ、\\nその前にあなたを倒すわ！": "Alors nous allons t’arrêter avant !",
    "主人公": "Héros",
    "そう簡単にわたしが倒せるかな？": "Croyez-vous me vaincre si facilement ?",
    "このイージスの盾で、君らのこうげきは防ぐぞ。": "L’Égide arrêtera tous vos coups !",
    "わたしには、ひるいなき魔力が身についた。": "Ma magie est désormais sans égale !",
    "マサムネの切れ味を、君らの体で味わうがいい！": "Goûtez au tranchant de Masamune !",
    "来たぞ、来たぞ！": "Ça vient ! Ça vient !",
    "では、そろそろ行くか！": "Allons-y !",
    "な、なんだ、これは！わたしの体が！": "Q-quoi ?! Mon corps !!",
    "何が起こったんだー！": "Que se passe-t-il ?!",
    "お前の秘宝は完全じゃないのさ！\\nここに最後の秘宝がある！": "Il te manque la dernière Relique !\\nElle est juste ici !",
    "あんたの秘宝は完全じゃないのよ！\\nここに最後の秘宝があるわ！": "Il te manque la dernière Relique !\\nElle est juste ici !",
    "アナタの秘宝はかんぜんじゃないのデス！\\nここに最後の秘宝がありマス！": "Il vous manque la dernière Relique !\\nNous la tenons ici !",
    "お前の秘宝は完全じゃない！\\nここに最後の秘宝がある！": "Pas toutes Reliques !\\nDernière ici !",
    "あなたの秘宝は完全じゃないわ！\\nここに最後の秘宝があるわ！": "Il te manque la dernière Relique !\\nElle est avec nous !",
    "く…そ……はかったな……大佐ー": "Maudit… vous m’avez piégé… Colonel !",
    "体が…くず……れる…": "Mon corps… se désagrège…",
    "いかん！\\nアポロンがばくはつするぞ！！": "Attention ! Apollon va exploser !!",
    "アポロンはばくはつした！": "Apollon a explosé !",
    "システムメッセージ": "Système",
    "(主人公名)！あぶない！！": "(主人公名) ! Attention !!",
    "バカなやつめ……": "Quel imbécile…",
    "バカなやつね……": "Quel imbécile…",
    "バカなやつデス……": "Quel imbécile…",
    "バカなやつだ……": "Quel idiot…",
    "バカね……": "Quel idiot…",
    "父さん！！": "Papa !!",
    "父サン！！": "Papa !!",
    "父さん、しっかり……": "Papa, tiens bon…",
    "父サン、しっかりしてクダサイ……": "Papa, tenez bon…",
    "……(主人公名)……": "… (主人公名)…",
    "父さん、死んじゃだめだ。": "Papa, ne meurs pas !",
    "父さん、死んじゃだめ。": "Papa, ne meurs pas !",
    "父サン、死んじゃだめデス。": "Papa, ne mourez pas !",
    "父さん、死んじゃだめよ。": "Papa, ne meurs pas !",
    "……": "…",
    "なんとかできないのか！？\\nこれじゃひどすぎる！": "On ne peut rien faire ?!\\nC’est trop injuste !",
    "なんとかできないの！？\\nこれじゃひどすぎるわ！": "On ne peut rien faire ?!\\nC’est trop injuste !",
    "なんとかできないのデスカ！？\\nこれじゃひどすぎマス！": "N’y a-t-il aucun moyen ?!",
    "仲間１": "Allié 1",
    "秘宝……\\p秘宝の力を使えば、\\nなんとかなるんじゃないか？": "Les Reliques…\\nEt si on utilisait leur pouvoir ?",
    "秘宝……\\p秘宝の力を使えば、\\nなんとかなるんじゃないの？": "Les Reliques…\\nEt si on utilisait leur pouvoir ?",
    "秘宝……\\p秘宝の力を使えバ、\\nなんとかなるんじゃないデスカ？": "Et si nous utilisions les Reliques ?",
    "仲間２": "Allié 2",
    "そうか！\\n秘宝か！\\p父さん、今助けるからね！": "Oui, les Reliques !\\nPapa, je vais te sauver !",
    "そうか！\\n秘宝ね！\\p父さん、今助けるからね！": "Oui, les Reliques !\\nPapa, je vais te sauver !",
    "そうか！\\n秘宝デスネ！\\p父サン、今助けマスからネ！": "Oui, les Reliques !\\nNous allons vous sauver, papa !",
    "そうか！\\n秘宝ね！\\p父さん、今助けるわね！": "Oui, les Reliques !\\nPapa, je vais te sauver !",
    "……ひ……ほ……う……は……\\n……い……か……ん……": "… Non… pas… les… Reliques…",
    "でも、秘宝のパワーで\\n何が起こるかわかんないぞ。": "Mais on ignore ce que les Reliques\\nvont déclencher…",
    "でも、秘宝のパワーで\\n何が起こるかわかんないわよ。": "Mais on ignore ce que les Reliques\\nvont déclencher…",
    "デモ、秘宝のパワーで\\n何が起こるかわからないデス。": "Mais leur effet est imprévisible…",
    "でも、秘宝のパワーで\\n何が起こるかわからないわ。": "Mais on ignore ce qu’elles vont faire…",
    "仲間３": "Allié 3",
    "悩んでてもしょうがないさ！\\n(主人公名)、秘宝を使えよ。": "Pas le temps d’hésiter !\\n(主人公名), utilise les Reliques !",
    "悩んでてもしょうがないわ！\\n(主人公名)、秘宝を使って。": "Pas le temps d’hésiter !\\n(主人公名), utilise les Reliques !",
    "悩んでてもしょうがないデス！\\p(主人公名)、\\n秘宝を使いマショウ。": "N’hésitons plus !\\n(主人公名), utilisons-les !",
    "悩んでてもしょうがない！\\n(主人公名)、秘宝を使えよ。": "Hésiter inutile !\\n(主人公名), utiliser Reliques !",
    "悩んでてもしょうがないわ！\\p(主人公名)、\\n秘宝を使いましょう。": "N’hésitons plus !\\n(主人公名), utilisons-les !",
    "やろうぜ！": "Allons-y !",
    "やろうよ！": "Allons-y !",
    "ヤリマショウ！": "Faisons-le !",
    "やろう！": "Allons-y !",
    "やりましょう！": "Faisons-le !",
    "……(主人公名)……\\nここまでお前についてきたんだ。\\pまかせるよ。": "… (主人公名)… on t’a suivi\\njusqu’ici. On te fait confiance.",
    "……(主人公名)……\\nここまであなたについてきたのよ。\\pまかせるわ。": "… (主人公名)… on t’a suivi\\njusqu’ici. On te fait confiance.",
    "……(主人公名)……\\nここまでアナタについてきたんデス。\\pまかせマス。": "… (主人公名)… nous vous suivons\\njusqu’au bout.",
    "……(主人公名)……\\nここまでキミについてきたんだ。\\pまかせるよ。": "… (主人公名)… on te fait confiance.",
    "……(主人公名)……\\nここまでお前についてきたんだ。\\pまかせる。": "… (主人公名)… moi confiance en toi.",
    "ありがとう、みんな！": "Merci à tous !",
    "アリガトウ、ミナサン！": "Merci à tous !",
    "父さん、秘宝を使うよ？": "Papa, je vais utiliser les Reliques…",
    "父サン、秘宝を使いマスヨ？": "Papa, j’utilise les Reliques…",
    "父さん、秘宝を使うわよ？": "Papa, je vais utiliser les Reliques…",
    "……だ……め……だ……": "… Non… arrête…",
    "母さんと約束したんだ。\\nかならず父さんと一緒に帰るって！": "J’ai promis à maman de rentrer\\nà la maison avec toi !",
    "母さんと約束したの。\\nかならず父さんと一緒に帰るって！": "J’ai promis à maman de rentrer\\nà la maison avec toi !",
    "母サンと約束したんデス。\\nかならず父サンと一緒に帰りマスって！": "J’ai promis à maman de vous ramener !",
    "母さんと約束したんだ。\\nかならず父さんと一緒に帰ると！": "Promis à maman rentrer avec papa !",
    "よし！\\nやろう！": "Allons-y !",
    "ヨシ！\\nやりマショウ！": "Faisons-le !",
    "よし！\\nやりましょう！": "Faisons-le !",
    "あなたは……？": "Qui êtes-vous… ?",
    "アナタハ……？": "Qui êtes-vous… ?",
    "わたしは、古き神々の一人です…\\n…この揺れは？": "Je suis l’une des anciennes divinités…\\nMais quelles sont ces secousses ?",
    "女神": "Déesse",
    "実は……": "En fait…",
    "説明しなくてもいいわ。\\nあなたの頭の中を見ればわかるから……": "Inutile d’expliquer, je vois tout\\ndans votre esprit…",
    "…なるほど……": "… Je comprends…",
    "なるほどじゃなくて、\\n父さんを助けて！": "Sauvez mon père, je vous en prie !",
    "なるほどじゃなくテ、\\n父サンを助けてクダサイ！": "S’il vous plaît, sauvez mon père !",
    "これで大丈夫。": "Voilà, c’est réglé.",
    "あなたのお父さんは助かるわ。": "Ton père est sauvé.",
    "……どうも……\\nほんとに神様なんですねー。": "… Merci… vous êtes vraiment\\nune déesse, alors.",
    "……どうもデス……\\nほんとに神様なんデスネ。": "… Merci… vous êtes vraiment\\nune déesse.",
    "……どうも……\\nほんとに神様なんですね。": "… Merci… vraiment déesse.",
    "ほんとはちょっとちがうけど、\\nどっちでもいいわ。": "Pas tout à fait, mais peu importe.",
    "それより、\\nこの震動を止めなくては！": "Il faut arrêter ces secousses !",
    "放っておくと、\\n世界がバラバラになってしまう。": "Sinon, le monde va se disloquer !",
    "神様なんでしょ。\\nピタッと止めてください。": "Vous êtes une déesse, arrêtez-les !",
    "神様なんデスヨネ。\\nピタッと止めてくだサイ。": "Arrêtez-les, vous êtes une déesse !",
    "何言ってるの！\\nここからじゃ無理だわ。": "Impossible d’ici !",
    "世界の中心まで行かないと。": "Il faut aller au centre du monde.",
    "わたし一人だと、\\nちょっとキツイかもね……": "Toute seule, ça risque d’être dur…",
    "あなたたち、一緒に来なさい！": "Vous, venez avec moi !",
    "さて、\\nこのサイズだと何かと不便ね…\\p…ちょっと待って……": "Cette taille est peu pratique…\\nattendez une seconde…",
    "これでいいわ……\\nさあ、そこの階段から行くわよ。": "Bien mieux !\\nPrenez ces escaliers.",
    "まったく、強引だよな。": "Elle ne doute de rien…",
    "まったく、強引ね。": "Quelle autorité…",
    "まったく、強引デスネ。": "Quelle détermination…",
    "まったく、強引だな。": "Elle très autoritaire.",
    "とうとう来たわ！\\nあれが最終防衛システムよ！": "Nous y voilà !\\nC’est le Système de défense final !",
    "準備はいい？": "Vous êtes prêts ?",
    "わたしが１体引き受けます。\\nあなたたちは、もう１体を！": "Je m’occupe du premier.\\nChargez-vous du second !",
    "じゃあ、早く準備して！": "Préparez-vous vite !",
    "しょうしんしょうめい、最後の戦いだ！\\nみんな、やるぞ！": "C’est vraiment le combat final !\\nEn avant !",
    "しょうしんしょうめい、最後の戦いよ！\\nみんな、やりましょう！": "C’est le combat final !\\nEn avant !",
    "しょうしんしょうめい、最後の戦いデス！\\nみんな、やりマショウ！": "Voici le combat final !\\nEn avant !",
    "しょうしんしょうめい、最後の戦いよ！\\nみんな、やるわよ！": "C’est le combat final !\\nAllons-y !",
    "よっしゃー！": "Ouais !!",
    "やったわ！": "On a réussi !!",
    "やりマシタ！": "Victoire !!",
    "どうもありがとう。\\n取りあえず揺れは止めたわ。": "Merci infiniment.\\nLes secousses ont cessé.",
    "あのー、\\nこれからどうしたらいいでしょう？": "Que devons-nous faire maintenant ?",
    "アノー、\\nこれからどうしたらいいデスカ？": "Que devons-nous faire maintenant ?",
    "わたしは、ここに残って\\nあちこち修理しなくてはいけないの。": "Je dois rester ici pour tout réparer.",
    "あなたたちは元の世界に帰りなさい。": "Rentrez dans votre monde.",
    "ハイ……": "D’accord…",
    "女神様、\\nあなたはいったい何なんですか？": "Déesse… qu’êtes-vous exactement ?",
    "女神サマ、\\nアナタはいったい何なのデスか？": "Déesse… qu’êtes-vous exactement ?",
    "わたしたちがつくったこの世界も、\\nいつかは壊れるわ。": "Même ce monde que nous avons créé\\nfinit par s’abîmer.",
    "それを修理するためにわたしがいるの。": "J’existe pour le réparer.",
    "誰かが呼んでくれるのを、\\n秘宝の姿で何千年も待っているの。": "Sous forme de Reliques, j’attends\\nqu’on m’appelle au fil des millénaires.",
    "そして、修理が終わると、\\nまた秘宝の姿に戻って\\p待ち続けるのよ。": "Puis, une fois la réparation achevée,\\nje redeviens les Reliques…",
    "…では、もう会えませんね。": "… Nous ne vous reverrons donc plus ?",
    "…では、もう会えまセンネ。": "… Nous ne vous reverrons plus ?",
    "そうね。": "En effet.",
    "でも、次に呼んでくれるのは、\\nあなたたちの子孫かもしれないわ。": "Mais peut-être que vos descendants\\nm’appelleront la prochaine fois.",
    "そうですね。\\nそれじゃ子どもたちに語りつぎましょう。": "Oui… nous raconterons tout\\nà nos enfants…",
    "そうデスネ。\\nそれじゃ子どもたちに語りつぎまショウ。": "Oui… nous le transmettrons\\nà nos enfants…",
    "そうですわね。\\nそれじゃ子どもたちに語りつぎましょう。": "Oui… nous transmettrons cette histoire…",
    "この秘宝の伝説を！": "La Légende des Reliques !",
    "コノ秘宝の伝説ヲ！": "La Légende des Reliques !",
    "……さようなら！": "… Adieu !",
    "……サヨウナラ！": "… Adieu !",
    "さようなら！": "Adieu !",
    "エレベーターが動きます。\\nそれで帰りなさい！": "L’ascenseur fonctionne !\\nRentrez chez vous !",
    "父さん！\\n大丈夫？": "Papa ! Ça va ?",
    "父サン！\\n大丈夫デスカ？": "Papa ! Vous allez bien ?",
    "ああ！": "Oui, ça va !",
    "……秘宝の正体があんな物だったとはな。": "… Dire que c’était ça, le secret\\ndes Reliques.",
    "そうだね。": "Oui.",
    "そうデスネ。": "Oui.",
    "そうだな。": "Oui.",
    "ふふ、世界はそんなに狭くないぞ。\\nもっといろんなところを見て回らなければ！": "Hé hé, le monde est vaste !\\nIl reste tant à explorer !",
    "父さん、その前に……": "Papa… avant ça…",
    "父サン、その前ニ……": "Papa… avant cela…",
    "ああ、わかってる。\\n母さんのところへ帰ろう！": "Oui, je sais.\\nRentrons retrouver ta mère !",
    "２体もいるのか…": "Il y en a deux… ?",
    "２体もいるの…": "Il y en a deux… ?",
    "２体もいるんデスカ…": "Il y en a deux… ?",
    "プレイヤー": "Héros",
    "あれを倒さないことには\\n世界は救えないわ！\\pわたしとあなたたちとで\\n最終防衛システムを止めるのよ！": "Nous devons l’arrêter ensemble\\npour sauver le monde !",
    "この手に世界の命運が\\nかかっているのか…\\pここまで来たらやるしかないな！": "Le destin du monde est entre nos mains…\\nAllons jusqu’au bout !",
    "この手に世界の命運が\\nかかっているのね…\\pここまで来たらやるしかないわ！": "Le destin du monde est entre nos mains…\\nAllons jusqu’au bout !",
    "この手に世界の命運が\\nかかっているンデスネ…\\pここまで来たらやるしかないデスネ！": "Le destin du monde dépend de nous…\\nEn avant !",
    "この手に世界の命運が\\nかかっている…\\pここまで来たらやるしかない！": "Destin du monde ici !\\nAller jusqu’au bout !",
    "この手に世界の命運が\\nかかっているのね…\\pここまで来たらやるしかないわね！": "Le destin du monde est entre nos mains…\\nAllons jusqu’au bout !",
    "なんとか無事に終わったようね。": "Tout est enfin terminé…",
    "これで一安心ですね。": "Quel soulagement.",
    "これで一安心デスネ。": "Quel soulagement.",
    "世界中のすべての人が知っていることより、\\nたくさんのことを知ったような気分だよ。": "J’ai l’impression d’avoir découvert\\nplus de secrets que quiconque.",
    "世界中のすべての人が知っていることより、\\nたくさんのことを知ったような気分よ。": "J’ai l’impression d’avoir découvert\\nplus de secrets que quiconque.",
    "世界中のすべての人が知っていることより、\\nたくさんのことを知ったような気分デス。": "Nous avons découvert tant de secrets.",
    "世界中のすべての人が知っていることより、\\nたくさんのことを知ったような気分だ。": "Tant de secrets découverts.",
    "世界中のすべての人が知っていることより、\\nたくさんのことを知ったような気分だわ。": "J’ai l’impression d’en savoir plus\\nque quiconque au monde.",
    "女神の声がして、\\nここで待てと言われたんだ。": "La voix de la Déesse m’a dit\\nd’attendre ici.",
    "この扉を開くには、\\nもっと秘宝が必要だ！": "Il faut davantage de Reliques\\npour ouvrir cette porte !",
    "発言者なし": "-",
    "扉が開く！": "La porte s’ouvre !",
    "どちらへ行きますか？": "Où voulez-vous aller ?",
    "入れない！": "Impossible d’entrer !",
}

MAPS = {
    "data/msg/world_007.mst": WORLD_007_FR,
    "data/msg/world_013.mst": WORLD_013_FR,
}


def main():
    p = TR_DIR / "dmst.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    cnt = 0
    missing = []
    for e in d["entries"]:
        sf = e["source_file"]
        if sf not in MAPS or e["translation_status"] != "untranslated":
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
    print(f"Alpha 15 DMST updated: +{cnt}, missing={len(missing)}")
    if missing:
        for eid, ja in missing[:10]:
            print("  MISSING:", eid, repr(ja))
        sys.exit(1)

    de = json.loads((TR_DIR / "exec_strings.json").read_text(encoding="utf-8"))
    out_rom = ROOT / "work/build/saga2_fr_alpha15.nds"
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
    (ROOT / "reports/build_alpha15.json").write_text(json.dumps(rep, indent=2, ensure_ascii=False), encoding="utf-8")
    patch_rep = make_patch.make_and_verify_patch(
        ROOT / "work/roms/saga2_jp.nds", out_rom, ROOT / "patches/saga2_fr_alpha15.xdelta", make_patch.find_xdelta()
    )
    (ROOT / "reports/patch_saga2_fr_alpha15.json").write_text(json.dumps(patch_rep, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"ROM: {out_rom} ({rep['output_size']}B, SHA256={rep['output_sha256']})")
    print(f"Replaced files: {rep['replaced_files_count']} | Replaced structured strings: {rep['replaced_strings_count']}")
    print(f"PATCH: {patch_rep['patch_file']} ({patch_rep['patch_size']}B, verified={patch_rep['verified_exact']})")


if __name__ == "__main__":
    main()
