# Problèmes connus et limitations — SaGa 2 FR (`Beta 02`)

## État des validations

- **Rendu Shift-JIS étendu `0x8540..0x856C` VALIDÉ en émulation** sur le dialogue d'ouverture (`iwa_min.NFTR`, capture utilisateur du 21/12/2026) : les accents et caractères français s'affichent proprement sans crash ni caractère corrompu.
- **Chaîne d'outils & tests automatisés (`10 / 10 OK`)** : round-trip bit-à-bit sur les 5 formats (`DMST`, `MSB`, `DNGC`, `DCPB`, `BIN`), codec français, polices `NFTR`, et patch `patches/saga2_fr_beta01.xdelta` (`292 442` B) vérifié bit-à-bit via `D:\Cartmod\tengai\xdelta.exe`.
- **Audit `Beta 02`** : `471 / 471` fichiers textuels complets, **`0` fichier restant**, **`0` résidu japonais réel** (voir [docs/AUDIT_BETA02.md](docs/AUDIT_BETA02.md)).

## Points restant à valider (pour `Beta 03` / `RC` / `v1.0`)

1. **Validation complète en émulateur (melonDS / DeSmuME)** — *non exécutée automatiquement*
   - `iwa_min.NFTR` est validé sur l'ouverture ; il reste à vérifier visuellement :
     - `system.NFTR` (9×9 — menus, création de personnage, objets, aide).
     - `btl88.NFTR` (8×8 — noms et messages de combat).
     - Clavier latin `overlay_0004.bin` (saisie du nom du héros et des compagnons).
     - Parcours complet : démarrage, création de groupe, menus, combats, sauvegardes/chargements, quêtes secondaires, musées et fin du jeu (recherche de troncatures, débordements graphiques ou crashs).

2. **Polissage visuel mineur des polices `NFTR`**
   - Sur `iwa_min.NFTR`, ajuster au besoin la chasse (`char_w`) de `Æ`/`Œ` et le centrage des trémas sur `ï`/`ÿ` si nécessaire après test en jeu.
   - Sur `system.NFTR` (9×9), vérifier la lisibilité des majuscules accentuées (`É`, `À`, `Ê`, …) et le contraste des contours sur `btl88.NFTR` (8×8).

3. **Ressources graphiques localisées en EN (37 fichiers `NCGR`/`NCLR`/`NSCR`)**
   - Inventoriées dans [docs/AUDIT_BETA02.md](docs/AUDIT_BETA02.md) (`data/0_title`, `data/bgd`, `data/menu/bg1`, `data/menu/bg2`, `data/menu/logo`). Non encore extraites en PNG ni localisées en français.

4. **Zones binaires non modifiées à surveiller en jeu**
   - `data/event/team_name_table.bin` (`948` B, `BIN\x00`, référencé dans `arm9.bin`, **non modifié par le patch EN**) : contient une table d'appariement de personnalités suivie de libellés japonais sur 12 octets (`0x17C..0x3B4`). Les noms affichés en jeu proviennent très probablement de `team_name_help.bin` (`DNGC`, déjà traduit à 100 %), mais un contrôle en jeu est recommandé.
   - `data/test/menu/gaya/msg_gaya_female.bin` et `msg_gaya_male.bin` (`4 252` B chacun) : situés dans `data/test/`, classifiés comme fichiers de test développeur inutilisés.

## Points résolus depuis Alpha 04

- ~~`xdelta3` absent de `PATH`~~ → Résolu (`D:\Cartmod\tengai\xdelta.exe` intégré dans `tools/make_patch.py`).
- ~~Extraction/réinsertion `arm9.bin`, `overlay_0001.bin`, `overlay_0004.bin`~~ → Résolu (`tools/exec_strings.py`, `tools/patch_ov4_keyboard.py` ; `46` chaînes ARM9 + `6` OV1 + clavier latin).
- ~~Terminologie `Méca`~~ → Remplacée partout par **`Robot`** / **`Robots`**.
- ~~8 faux positifs japonais dans `audit_texts.py`~~ → Balises variables légitimes `(主人公名）` et `(仲間名１..３)` exclues ; **`0` résidu japonais réel**.
