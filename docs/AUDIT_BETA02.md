# Audit exhaustif — Beta 02 (`SaGa 2 FR`)

Date : 2026-12-21  
Build de référence : `work/build/saga2_fr_beta01.nds`  
Patch `xdelta3` vérifié : `patches/saga2_fr_beta01.xdelta` (`292 442` B)

## 1. Bilan par format (471 fichiers complets, 0 restant)

| Format / Source | Traduits | Ignorés (`skipped`) | Non traduits | Statut |
|---|---:|---:|---:|---|
| `DMST` (`.mst` — scénario, musées, quêtes, tutoriel) | **12 361** | 0 | **0** | **100 % — Texte traduit** |
| `MSB` (`.msb` — messages système/terrain/combat) | **477** | 0 | **0** | **100 % — Texte traduit** |
| `DNGC` (`.bin` — objets, armes, ennemis, lieux, chaînes, aide) | **6 908** | 696 | **0** | **100 % — Texte traduit** |
| `DCPB` (`.scripb` — scripts joueur visibles) | **1 202** | 3 893 *(clés moteur)* | **0** | **100 % — Texte traduit** |
| `BIN` (`sound_musicbox.bin`, `meatdic_race.bin`) | **69** | 0 | **0** | **100 % — Texte traduit** |
| `exec_strings` (`arm9.bin` + `overlay_0001.bin`) | **52** | 30 | **0** | **100 % — Texte traduit** |
| **Total actif** | **21 069** | **4 619** | **0** | **100 % des textes joueur visibles identifiés** |

*Distinction importante* : Le rapport brut `progress.json` affiche `21 017 / 24 910 = 84,37 %` parce qu'il inclut les **3 893 clés moteur internes `DCPB`** volontairement protégées (`skipped`) afin de ne jamais casser les scripts événementiels.

## 2. Vérification des chaînes japonaises résiduelles

`python tools/audit_texts.py` détectait 8 entrées contenant des caractères japonais dans la colonne `fr`. Vérification manuelle : **100 % sont des balises variables dynamiques obligatoires** du moteur (toutes présentes à l'identique dans le japonais source) :

- `dmst:data/msg/MUESE1.mst:0217:00` : `(主人公名）` *(parenthèse fermante pleine largeur conforme au source JP)*
- `dmst:data/msg/SUBEVENT7.mst:0047/0055/0063/0072:00` : `(仲間名３)`
- `dmst:data/msg/world_001.mst:0028/0030/0031:00` : `(仲間名１)`, `(仲間名２)`, `(仲間名３)`

**Résidu japonais réel : `0`.**

## 3. Classification des zones suspectes non indexées

| Fichier | Taille | Modifié par EN ? | Classification | Action |
|---|---:|---|---|---|
| `data/event/team_name_table.bin` | 948 B | Non (`BIN\x00`) | **Zone à investiguer / Texte potentiel** | Contient des noms d'équipe JP (`一致`, `天敵`, `ツッパリ軍団`, …) ; `team_name_help.bin` (`DNGC`) est déjà traduit à 100 %. À vérifier en jeu si lu à l'écran. |
| `data/test/menu/gaya/msg_gaya_female.bin` | 4 252 B | Non | **Faux positif / fichier de test inutilisé** | Dossier `data/test/` laissé par les développeurs. |
| `data/test/menu/gaya/msg_gaya_male.bin` | 4 252 B | Non | **Faux positif / fichier de test inutilisé** | Dossier `data/test/` laissé par les développeurs. |

## 4. Ressources graphiques modifiées par le patch EN (37 fichiers)

Non modifiées à ce stade (hors scope texte binaire, documentées pour une passe graphique ultérieure éventuelle) :

- `data/0_title/` (7) : `co_logo.{NCGR,NCLR,NSCR}`, `op_logo.{NCGR,NSCR}`, `op_txt.{NCGR,NSCR}`
- `data/bgd/` (3) : `0009.NCGR`, `0010.{NCGR,NSCR}`
- `data/menu/bg1/` (22) : `btn_ev0.NCGR`, `d_font.NCGR`, `info_00.{NCGR,NSCR}`, `info_01.{NCGR,NSCR}`, `m_muse.{NCGR,NSCR}`, `m_shop.{NCGR,NSCR}`, `p_ren1.NCGR`, `p_ren2.{NCGR,NCLR,NSCR}`, `renkei2..4.NCGR`, `w_style.NCGR`, `w_ttl15.NCGR`, `w_ttl17.NCGR`, `zenmetsu.{NCGR,NSCR}`
- `data/menu/bg2/` (2) : `bg_sl.{NCGR,NSCR}`
- `data/menu/logo/` (3) : `co_logo.{NCGR,NCLR,NSCR}`

## 5. État de la validation technique (règle de transparence)

- **Validé automatiquement (`10 / 10 OK`)** : round-trip binaire bit-à-bit (`DMST`, `MSB`, `DNGC`, `DCPB`, `BIN`), codec français `0x8540..0x856C`, échappements/variables, intégrité des 3 polices `NFTR`, vérification bit-à-bit du patch `xdelta3`.
- **Validé visuellement en émulateur (capture utilisateur)** : `iwa_min.NFTR` (dialogue d'ouverture `world_000.mst`, accents français `àâäæçéèêëîïôöœùûüÿ ÀÂÄÆÇÉÈÊËÎÏÔÖŒÙÛÜŸ`).
- **NON encore validé en émulateur** :
  - Rendu de `system.NFTR` et `btl88.NFTR` en combat et dans les menus.
  - Saisie au clavier latin (`overlay_0004.bin`) lors de la création de personnage.
  - Parcours complet (début → fin du jeu, sauvegardes, quêtes secondaires, musées, débordements graphiques éventuels).
