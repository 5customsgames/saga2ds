"""Translate ALL player-visible DCPB (.scripb) strings by unique JA key (skipping engine/path tags)."""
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

# Engine / script-internal keys inside DCPB that must NEVER be translated
DCPB_SKIP_JA = {
    " バトルかいし", "../data/msg/MUESE2.mst", "4-1", "4-2", "4-3", "4-4", "5-1", "5-2", "5-3",
    "in", "out", "ウィンドウ消します", "入ってきている", "再度きている", "更新確認",
}

DCPB_JA_TO_FR: dict[str, str] = {
    "30000ケロ手に入れた！": "30 000 Kero obtenus !",
    "○○ＭＰを手に入れた！": "○○ PM obtenus !",
    "『M1934』を手に入れた！": "« M1934 » obtenu !",
    "『ちいさくなーれ』を使った！": "« Rétrécis ! » utilisé !",
    "『なぞの紙キレ』を手に入れた！": "« Papier mystérieux » obtenu !",
    "『なぞの紙キレ』を渡した！": "« Papier mystérieux » donné !",
    "『ひだまりの結晶』を渡す？": "Donner « Cristal solaire » ?",
    "『エアバッシュ』を手に入れた！": "« Ruée aérienne » obtenu !",
    "『エリクサー』を手に入れた！": "« Élixir » obtenu !",
    "『カリオペのゆびわ』を渡した！": "« Anneau de Calliope » donné !",
    "『カリオペの首飾り』を渡した！": "« Collier de Calliope » donné !",
    "『ガラクタＧ』を渡した！": "« Bricole G » donné !",
    "『ガラクタＮ』を渡した！": "« Bricole N » donné !",
    "『ガラクタＺ』を渡した！": "« Bricole Z » donné !",
    "『ガラスの剣』を手に入れた！": "« Épée de verre » obtenue !",
    "『クローバーの結晶』を手に入れた！": "« Cristal de Trèfle » obtenu !",
    "『コテージ』を手に入れた！": "« Refuge » obtenu !",
    "『サブマシンガン』を手に入れた！": "« Pistolet-mitrailleur » obtenu !",
    "『サークレット』を手に入れた！": "« Diadème » obtenu !",
    "『ストレージデバイス』を手に入れた！": "« Unité de stockage » obtenue !",
    "『ストレージデバイス』を渡した！": "« Unité de stockage » donnée !",
    "『スペードの結晶』を手に入れた！": "« Cristal de Pique » obtenu !",
    "『ダイヤの結晶』を手に入れた！": "« Cristal de Carreau » obtenu !",
    "『ドラゴンの盾』を手に入れた！": "« Bouclier dragon » obtenu !",
    "『ハイポーション』を手に入れた！": "« Potion supérieure » obtenue !",
    "『ハートの結晶』を手に入れた！": "« Cristal de Cœur » obtenu !",
    "『バリアジャケット』を手に入れた！": "« Veste barrière » obtenue !",
    "『ビームライフル』を手に入れた！": "« Fusil laser » obtenu !",
    "『フレアの書』を手に入れた！": "« Tome de Brasier » obtenu !",
    "『ブラックボックス』を渡す？": "Donner la « Boîte noire » ?",
    "『プリンセスサーベル』を手に入れた！": "« Sabre royal » obtenu !",
    "『ポーション』を手に入れた！": "« Potion » obtenue !",
    "『ミサイル』を手に入れた！": "« Missiles » obtenus !",
    "『メンテナンスキット』を手に入れた！": "« Kit d’entretien » obtenu !",
    "『メンテナンスキット』を渡した！": "« Kit d’entretien » donné !",
    "『リセットユニット』を手に入れた！": "« Unité de remise » obtenue !",
    "『リセットユニット』を渡した！": "« Unité de remise » donnée !",
    "『レイジングケイン』を手に入れた！": "« Canne furieuse » obtenue !",
    "『レオパルト２』を手に入れた！": "« Léopard 2 » obtenu !",
    "『レオパルトＸＧ』を手に入れた！": "« Léopard XG » obtenu !",
    "『下水道のカギ』を手に入れた！": "« Clé des égouts » obtenue !",
    "『不殺の天空丸』を渡す？": "Donner « Tenkûmaru » ?",
    "『世界の光玉』を手に入れた！": "« Joyau du Monde » obtenu !",
    "『剛毅の光玉』を手に入れた！": "« Joyau de Force » obtenu !",
    "『太陽の光玉』を手に入れた！": "« Joyau du Soleil » obtenu !",
    "『女神の羽根』を手に入れた！": "« Plume de Déesse » obtenue !",
    "『妖精のガラス瓶』を手に入れた！": "« Fiole féerique » obtenue !",
    "『孔明の靴』を手に入れた！": "« Sandales de Kong Ming » obtenues !",
    "『巨人族の雫』を手に入れた！": "« Gouttes de géant » obtenues !",
    "『思考回路』を手に入れた！": "« Circuit logique » obtenu !",
    "『恋人の光玉』を手に入れた！": "« Joyau des Amoureux » obtenu !",
    "『悪魔の光玉』を手に入れた！": "« Joyau du Diable » obtenu !",
    "『愚者の光玉』を手に入れた！": "« Joyau du Fou » obtenu !",
    "『手榴弾』を手に入れた！": "« Grenades » obtenues !",
    "『星夜のペンダント』を手に入れた！": "« Pendentif étoilé » obtenu !",
    "『星屑の杖』を手に入れた！": "« Bâton stellaire » obtenu !",
    "『月の雫』を手に入れた！": "« Larme de lune » obtenue !",
    "『月の雫』を渡す？": "Donner « Larme de lune » ?",
    "『月夜のペンダント』を手に入れた！": "« Pendentif lunaire » obtenu !",
    "『朱色のかんざし』を手に入れた！": "« Épingle écarlate » obtenue !",
    "『核爆弾』を手に入れた！": "« Bombe nucléaire » obtenue !",
    "『武家諸法度』を渡した！": "« Buke Shohatto » donné !",
    "『死の剣』を手に入れた！": "« Épée funeste » obtenue !",
    "『波動砲』を手に入れた！": "« Canon à ondes » obtenu !",
    "『流れ星のカケラ』を手に入れた！": "« Éclat de météore » obtenu !",
    "『流れ星のカケラ』を渡す？": "Donner « Éclat de météore » ?",
    "『満月の光玉』を手に入れた！": "« Joyau de la Lune » obtenu !",
    "『源氏の小手』を手に入れた！": "« Gantelets Genji » obtenus !",
    "『牢屋のカギ』を手に入れた！": "« Clé du cachot » obtenue !",
    "『皇帝の光玉』を手に入れた！": "« Joyau de l’Empereur » obtenu !",
    "『真実の瞳』でよく見える！": "Tout est clair grâce à l’« Œil de Vérité » !",
    "『秘密のお菓子』を手に入れた！": "« Douceurs secrètes » obtenues !",
    "『竜鱗の兜』を手に入れた！": "« Heaume draconique » obtenu !",
    "『竜鱗の小手』を手に入れた！": "« Gantelets draconiques » obtenus !",
    "『竜鱗の鎧』を手に入れた！": "« Armure draconique » obtenue !",
    "『竜鱗の靴』を手に入れた！": "« Bottes draconiques » obtenues !",
    "『虎革』を手に入れた！": "« Peau de tigre » obtenue !",
    "『虎革の三味線』を手に入れた！": "« Shamisen tigré » obtenu !",
    "『解呪の蜜』を手に入れた！": "« Miel purifiant » obtenu !",
    "『銀の小手』を手に入れた！": "« Gantelets d’argent » obtenus !",
    "あ、(主人公名)さん\\nいらっしゃいです～♪": "Oh, (主人公名) !\\nBienvenue !",
    "あげない": "Ne pas offrir",
    "あげる": "Offrir",
    "あのね、ポリきめたのー！\\p（主人公名）ちゃんの\\nおてつだいするんだよォー！": "Écoute, Poly a décidé !\\pElle va aider （主人公名） !",
    "ありがとう、ポリニア。": "Merci, Polynia.",
    "あー、(主人公名)ちゃんだよォー！": "Oh, c’est (主人公名) !!",
    "いいえ": "Non",
    "いつだって、ぜんりょくだよォー！\\pたくさんのダメージで、\\nてきをやっつけちゃおうよォー！": "Toujours à fond !\\pÉcrase les ennemis avec\\nun maximum de dégâts !",
    "いらっしゃいませ～\\nゆっくり見ていってくださいね。": "Bienvenue !\\nPrenez votre temps.",
    "いらっしゃいませ～\\n何かおさがしですか？": "Bienvenue !\\nVous cherchez quelque chose ?",
    "いらっしゃいませ～\\n何の御用ですか？": "Bienvenue !\\nQue puis-je pour vous ?",
    "えへへ。": "Hé hé hé.",
    "お玉が仲間になった": "Otama rejoint l’équipe !",
    "お金が欲しい": "De l’argent",
    "がんばってね！": "Bon courage !",
    "きかない": "Ne pas écouter",
    "きく": "Écouter",
    "きょじんになりたいなぁ": "J’aimerais devenir géant.",
    "ここは奉行所でござる。": "Ici siège le magistrat.",
    "ここは旅立ちの町です": "Voici la Ville du Départ.",
    "ここは通っている？": "Ça passe par ici ?",
    "これがジョニーが欲しがっていた本かな？": "Serait-ce le livre que veut Johnny ?",
    "しかし、持ち物がいっぱいだった…": "Mais votre inventaire est plein…",
    "じゃ、送るよ！": "D’accord, je vous y envoie !",
    "すべての耐性がついた！": "Résistance totale acquise !",
    "そうなのォー！": "C’est vrai !",
    "そう？\\n他のお店にいきたいときは声かけてよ。": "Ah bon ?\\nParle-moi si tu veux aller ailleurs.",
    "ためさない": "Ne pas essayer",
    "ためす": "Essayer",
    "だいじょうぶかい？": "Tout va bien ?",
    "どこにいきますか？": "Où voulez-vous aller ?",
    "どこにいく？": "Où aller ?",
    "どこにも行かない": "Nulle part",
    "どこにも行かない。": "Nulle part.",
    "はい": "Oui",
    "まぶしくて何も見えない！": "Trop éblouissant, on ne voit rien !",
    "やめたよ。": "Annulé.",
    "やめる": "Annuler",
    "アイテムが欲しい": "Un objet",
    "アシュラさまばんざい！": "Vive le seigneur Ashura !",
    "アタッカー射出": "Déploiement d’attaquant",
    "アビリティ『エナジー』を取得した！": "Aptitude « Énergie » acquise !",
    "アビリティ『ステルス』を取得した！": "Aptitude « Furtivité » acquise !",
    "アビリティ『テレポート』を取得した！": "Aptitude « Téléportation » acquise !",
    "アビリティ『トラップ解除』を取得した！": "Aptitude « Désamorçage » acquise !",
    "アビリティ『マグマ無効』を取得した！": "Aptitude « Bouclier magma » acquise !",
    "アビリティ『先制』を取得した！": "Aptitude « Initiative » acquise !",
    "アビリティ『発掘』を取得した！": "Aptitude « Excavation » acquise !",
    "アビリティ『破壊』を取得した！": "Aptitude « Démolition » acquise !",
    "アビリティ『秘宝探知』を取得した！": "Aptitude « Détecteur » acquise !",
    "アビリティ『鍛錬』を取得した！": "Aptitude « Discipline » acquise !",
    "アビリティ『高速移動』を取得した！": "Aptitude « Course rapide » acquise !",
    "アポトロス": "Atropos",
    "アポロン様ばんざい！": "Vive le seigneur Apollon !",
    "アレイト": "Érato",
    "アレイトが助けてくれるようになった": "Érato vous vient désormais en aide.",
    "アレイトが評価してくれた": "Érato a évalué votre combat.",
    "ウラニアが仲間からはずれた": "Urania quitte l’équipe.",
    "ウラニアが仲間になった": "Urania rejoint l’équipe !",
    "ウラニアが助けてくれるようになった": "Urania vous vient désormais en aide.",
    "ウラニアが帰っていった": "Urania est rentrée chez elle.",
    "ウラニアが評価してくれた": "Urania a évalué votre combat.",
    "エウテル": "Eutère",
    "エウテルが助けてくれるようになった": "Eutère vous vient désormais en aide.",
    "エウテルが評価してくれた": "Eutère a évalué votre combat.",
    "エネルギーをためている": "Accumulation d’énergie…",
    "カイが仲間になった": "Kai rejoint l’équipe !",
    "カリオペ": "Calliope",
    "カリオペが助けてくれるようになった": "Calliope vous vient désormais en aide.",
    "カリオペが評価してくれた": "Calliope a évalué votre combat.",
    "ガーディアンばんざい！": "Vive les Gardiens !",
    "キャンセラーにより連携がふうじられた！": "Chaînes bloquées par le Neutraliseur !",
    "キャンセラー射出": "Déploiement du Neutraliseur",
    "クロートー": "Clotho",
    "ジャアネ☆": "À plus !",
    "スタンから回復した": "Remis de l’étourdissement.",
    "タレイア": "Thalie",
    "タレイアが助けてくれるようになった": "Thalie vous vient désormais en aide.",
    "タレイアが評価してくれた": "Thalie a évalué votre combat.",
    "ダメージを受けなくなった": "Immunisé aux dégâts !",
    "トラップを解除した！！": "Piège désamorcé !!",
    "ドラゴンばんざい！": "Vive le Dragon !",
    "ビット射出": "Déploiement de module",
    "ビーナス様ばんざい！": "Vive Dame Vénus !",
    "プレゼントする": "Offrir",
    "ポジションチェンジ": "Changement de position",
    "ポリと(主人公名)ちゃんはなかよしなんだよォー！\\nだから、おてつだいするのー！\\pこれからはいつでもよんでねー！": "Poly et (主人公名) sont les meilleurs\\namis du monde !\\pAppelle-moi quand tu veux !",
    "ポリニア": "Polynia",
    "ポリニアが助けてくれるようになった": "Polynia vous vient désormais en aide.",
    "ポリニアが評価してくれた": "Polynia a évalué votre combat.",
    "マヒから回復した": "Guéri de la paralysie.",
    "ミニマップの機能が拡張された！": "Mini-carte améliorée !",
    "ミニマップ機能が拡張された！": "Mini-carte améliorée !",
    "ミューズとの関係をたち切った": "Liens avec les Muses rompus.",
    "ミューズの助けを断る": "Refuser l’aide des Muses",
    "ミューズの園へ行けるようになった！": "Accès aux Jardins des Muses débloqué !",
    "メガスマッシュ": "Méga-Frappe",
    "メルメネ": "Melmène",
    "メルメネが助けてくれるようになった": "Melmène vous vient désormais en aide.",
    "メルメネが評価してくれた": "Melmène a évalué votre combat.",
    "モンスターがひそんでいた！！": "Embuscade !",
    "ラケシス": "Lachésis",
    "リミットドライブが発動した！": "Surcharge activée !",
    "リミットドライブが解放された": "Surcharge désactivée.",
    "リンが仲間になった": "Lin rejoint l’équipe !",
    "レイオー": "Lio",
    "レイオーが助けてくれるようになった": "Lio vous vient désormais en aide.",
    "レイオーが評価してくれた": "Lio a évalué votre combat.",
    "レプシラ": "Repsira",
    "レプシラが助けてくれるようになった": "Repsira vous vient désormais en aide.",
    "レプシラが評価してくれた": "Repsira a évalué votre combat.",
    "ローニンが仲間になった": "Rônin rejoint l’équipe !",
    "亡者の闘技場": "Arène des Morts",
    "亡者の闘技場について説明を聞く": "Écouter l’explication",
    "亡者の闘技場に挑戦する": "Défier l’Arène des Morts",
    "亡者の闘技場へ行けるようになった！": "Accès à l’Arène des Morts débloqué !",
    "仲間からはずす": "Retirer du groupe",
    "仲間から話が聞けるようになった！": "Discussions de groupe débloquées !",
    "仲間との関係をたち切った": "Liens avec les alliés rompus.",
    "仲間との関係をたち切る": "Rompre les liens du groupe",
    "仲間にする": "Recruter",
    "体力、特殊能力、状態異常が全回復した！！": "PV, capacités et états restaurés à fond !!",
    "体力、特殊能力、状態異常が回復した！": "PV, capacités et états restaurés !",
    "体力、特殊能力が少し回復した": "PV et capacités un peu restaurés.",
    "体力が全回復した！": "PV entièrement restaurés !",
    "体調がかなり良くなった！": "Forme nettement améliorée !",
    "体調がちょっと良くなった": "Forme légèrement améliorée.",
    "体調が完全に良くなった！！": "Forme complètement rétablie !!",
    "何も良くならなかった…": "Aucune amélioration…",
    "何も起こらなかった……": "Il ne se passe rien…",
    "元の世界に戻る": "Retourner au monde précédent",
    "先生が仲間になった": "Le Maître rejoint l’équipe !",
    "全員の能力がアップした！": "Capacités de tous augmentées !",
    "出入口": "Entrée / Sortie",
    "助けを断る": "Refuser l’aide",
    "助けを頼む": "Demander de l’aide",
    "取引しない": "Refuser",
    "取引する": "Échanger",
    "右エレベータ起動！": "Ascenseur droit activé !",
    "女神が仲間になった": "La Déesse rejoint l’équipe !",
    "女神の力が使えなくなった": "Pouvoir de la Déesse désactivé.",
    "女神の力を使おうとしている": "Activation du pouvoir divin…",
    "宝箱を発掘した！！": "Coffre déterré !!",
    "宝箱トラップバトル！": "Coffre piégé !",
    "宝箱トラップバトル２！": "Coffre piégé !",
    "宿屋": "Auberge",
    "宿屋・ＰＵＢ前": "Devant l’auberge / taverne",
    "属性耐性がついた！": "Résistance élémentaire acquise !",
    "山の神様ばんざい！": "Vive le Dieu de la montagne !",
    "戦ってくれ！": "Viens te battre !",
    "手伝い？": "De l’aide ?",
    "持ち物がいっぱいだった…": "Inventaire plein…",
    "新たなトレジャーポイントが追加された": "Nouveau point de trésor ajouté !",
    "武器屋": "Armurerie",
    "武器屋・道具屋１号店前": "Devant l’armurerie / boutique n°1",
    "武器屋２号店前": "Devant l’armurerie n°2",
    "江戸城ばんざい！": "Vive le château d’Edo !",
    "混乱から回復した": "Guéri de la confusion.",
    "渡さない": "Garder",
    "渡す": "Donner",
    "爆発宝箱だった！！": "Coffre explosif !!",
    "父親が仲間になった": "Père rejoint l’équipe !",
    "犬死にだった": "Mort en vain…",
    "眠りから回復した": "Réveillé.",
    "砲台回転": "Rotation de la tourelle",
    "秘宝『イージスの盾』を手に入れた！": "Relique « Bouclier Égide » obtenue !",
    "秘宝『不死鳥の瞳』を手に入れた！": "Relique « Œil du Phénix » obtenue !",
    "秘宝『力のマギ』を手に入れた！": "Relique « Cristal de Force » obtenue !",
    "秘宝『天使の翼』を手に入れた！": "Relique « Ailes d’Ange » obtenues !",
    "秘宝『太陽の松明』を手に入れた！": "Relique « Torche solaire » obtenue !",
    "秘宝『奇跡の羅針盤』を手に入れた！": "Relique « Boussole miraculeuse » obtenue !",
    "秘宝『妖精のりんぷん』を手に入れた！": "Relique « Poudre de Fée » obtenue !",
    "秘宝『月兎の耳』を手に入れた！": "Relique « Oreilles du Lapin lunaire » obtenues !",
    "秘宝『正宗』を手に入れた！": "Relique « Masamune » obtenue !",
    "秘宝『毒のマギ』を手に入れた！": "Relique « Cristal de Poison » obtenue !",
    "秘宝『氷のマギ』を手に入れた！": "Relique « Cristal de Glace » obtenue !",
    "秘宝『炎のマギ』を手に入れた！": "Relique « Cristal de Feu » obtenue !",
    "秘宝『犬神の像』を手に入れた！": "Relique « Statue d’Inugami » obtenue !",
    "秘宝『神木の杖』を手に入れた！": "Relique « Bâton de l’Arbre divin » obtenu !",
    "秘宝『稲妻のマギ』を手に入れた！": "Relique « Cristal de Foudre » obtenue !",
    "秘宝『竜の角笛』を手に入れた！": "Relique « Cor du Dragon » obtenu !",
    "秘宝『精霊の鏡』を手に入れた！": "Relique « Miroir des Esprits » obtenue !",
    "秘宝『素早さのマギ』を手に入れた！": "Relique « Cristal de Célérité » obtenue !",
    "秘宝『防御のマギ』を手に入れた！": "Relique « Cristal de Défense » obtenue !",
    "秘宝『風の道標』を手に入れた！": "Relique « Girouette des Vents » obtenue !",
    "秘宝『魔力のマギ』を手に入れた！": "Relique « Cristal d’Éther » obtenue !",
    "秘宝をすべてうばわれた！！": "Toutes les Reliques ont été volées !!",
    "秘宝をもとめるもの－アイテムを渡さなかった－": "Quête Relique : objet gardé.",
    "秘宝をもとめるもの－アイテム取得－": "Quête Relique : objet obtenu.",
    "秘宝をもとめるもの－前半終了！－": "Quête Relique : 1re partie finie !",
    "秘宝数": "Reliques",
    "究極合体！！": "Fusion ultime !!",
    "竜神様ばんざい！": "Vive le Dieu dragon !",
    "第３形態スイッチ": "Passage forme 3",
    "第３形態移行": "Transition forme 3",
    "第５形態移行": "Transition forme 5",
    "能力をダウンさせた！": "Capacités diminuées !",
    "能力をダウンさせて、耐性を無効化した！": "Capacités réduites, résistances annulées !",
    "自分たちを攻撃した": "S’est attaqué à son groupe !",
    "自分を攻撃した": "S’est attaqué lui-même !",
    "虫に変わった！": "Transformé en insecte !",
    "行かない": "Ne pas y aller",
    "覆面が仲間になった": "Masqué rejoint l’équipe !",
    "覆面の装備を取り戻した": "Équipement de Masqué retrouvé !",
    "言い伝えによると、\\n南の森にあるとありますね。": "Selon la légende,\\nelle est dans la forêt du sud.",
    "買う": "Acheter",
    "買わない": "Ne pas acheter",
    "逃走に失敗した": "Fuite échouée.",
    "連携が使えるようになった！": "Chaînes débloquées !",
    "連携が解放された": "Chaîne libérée.",
    "運命の糸が強化された！": "Fil du Destin renforcé !",
    "道具屋": "Boutique",
    "道具屋２号店前": "Devant la boutique n°2",
    "鍛錬により、能力がダウンしている": "Discipline active : stats réduites.",
    "闘志がわきあがった！": "L’ardeur au combat monte !",
    "防御力がアップした！": "Défense augmentée !",
    "魂の暗域": "Zone Obscure des Âmes",
    "魂の暗域に挑戦する": "Défier la Zone Obscure",
    "魂の暗域へ行けるようになった！": "Accès à la Zone Obscure débloqué !",
    "２５０ＭＰを手に入れた！": "250 PM obtenus !",
    "３０ＭＰを手に入れた！": "30 PM obtenus !",
    "５００ＭＰを手に入れた！": "500 PM obtenus !",
}


def main():
    p = TR_DIR / "dcpb.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    tr_cnt = 0
    sk_cnt = 0
    for e in d["entries"]:
        if e.get("translation_status") != "untranslated":
            continue
        ja = e["ja"]
        if ja in DCPB_SKIP_JA:
            e["translation_status"] = "skipped"
            e["validation_status"] = "auto_ok"
            sk_cnt += 1
        elif ja in DCPB_JA_TO_FR:
            e["fr"] = DCPB_JA_TO_FR[ja]
            e["translation_status"] = "translated"
            e["validation_status"] = "auto_ok"
            tr_cnt += 1
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False), encoding="utf-8")
    left = sum(1 for e in d["entries"] if e.get("translation_status") == "untranslated")
    print(f"DCPB applied: +{tr_cnt} translated, +{sk_cnt} skipped, {left} remaining untranslated")

    out_rom = ROOT / "work/build/saga2_fr_alpha07_dcpb.nds"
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
    (ROOT / "reports/build_alpha07_dcpb.json").write_text(json.dumps(rep, indent=2, ensure_ascii=False), encoding="utf-8")

    patch_rep = make_patch.make_and_verify_patch(
        ROOT / "work/roms/saga2_jp.nds", out_rom, ROOT / "patches/saga2_fr_alpha07_dcpb.xdelta", make_patch.find_xdelta()
    )
    (ROOT / "reports/patch_saga2_fr_alpha07_dcpb.json").write_text(json.dumps(patch_rep, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"ROM: {out_rom} ({rep['output_size']}B, SHA256={rep['output_sha256']})")
    print(f"Replaced files: {rep['replaced_files_count']} | Replaced structured strings: {rep['replaced_strings_count']}")
    print(f"PATCH: {patch_rep['patch_file']} ({patch_rep['patch_size']}B, verified={patch_rep['verified_exact']})")


if __name__ == "__main__":
    main()
