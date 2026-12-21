# Problèmes connus et limitations

## Validations récentes

- **Rendu Shift-JIS étendu `0x8540..0x856C` VALIDÉ en émulation** sur le dialogue d'ouverture (`iwa_min.NFTR`, capture utilisateur du 21/12/2026) : `Garde cette Relique « sacrée » : àâäæçéèêëîïôöœùûüÿ ÀÂÄÆÇÉÈÊËÎÏÔÖ` s'affiche proprement sans crash ni caractère corrompu.
  - Les derniers caractères de la ligne de test (`ŒÙÛÜŸ.`) ont été tronqués uniquement à cause de la longueur excessive de la phrase de test sur une seule ligne.
  - **Polissage visuel mineur prévu** : ajouter `+1 px` de chasse/espacement (`char_w`) sur `Æ`/`Œ` et recentrer légèrement les trémas de `ï` et `ÿ`.

## Points à vérifier / compléter

1. **Test en émulation des autres écrans à compléter**
   - `iwa_min.NFTR` est validé sur le dialogue d'ouverture. Reste à valider visuellement `system.NFTR` (menus, création de personnage, objets) et `btl88.NFTR` (combat).

2. ~~`xdelta3` non installé dans `PATH`~~ — **Résolu** : `tools/make_patch.py` utilise `D:\Cartmod\tengai\xdelta.exe` (variable `XDELTA_BIN` ou option `--xdelta` également supportées). Patch `patches/saga2_fr_alpha04_poc.xdelta` généré et vérifié bit-à-bit.

## Points techniques à investiguer (non bloquants pour PoC)

3. **Extraction `arm9.bin`, `overlay_0001.bin` et `overlay_0004.bin` non encore automatisée**
   - Les 32 régions diff JP/EN d'ARM9, les messages de combat d'Overlay 1 (`0x037FE4..0x038108`) et le clavier de saisie d'Overlay 4 (`0x0202E0..0x0206A1`) sont repérés, mais l'extracteur/réinséreur dédié reste à développer en `Alpha 05`.

4. **Ressources graphiques localisées en EN (37 fichiers `NCGR`/`NCLR`/`NSCR`)**
   - Non encore exportées en PNG ni traduites (`data/0_title`, `data/bgd`, `data/menu/bg1`, `data/menu/bg2`, `data/menu/logo`).

5. **Qualité visuelle à affiner dans `system.NFTR` (9×9)**
   - Les majuscules accentuées (`É`, `À`, `Ê`, etc.) touchent la ligne supérieure de la cellule 9×9 ; vérifier en jeu si le rendu est lisible ou s'il faut réduire légèrement la hauteur de corps des majuscules accentuées.
   - Sur `btl88.NFTR` (8×8), vérifier le rendu exact des couleurs de contour (palette en jeu).

6. ~~Validation du comportement du moteur sur `0x85xx`~~ — **VALIDÉ en émulation** sur `iwa_min.NFTR` (21/12/2026). À vérifier encore sur `system.NFTR` et `btl88.NFTR`.

7. **Fichiers candidats non indexés à auditer**
   - `data/event/team_name_table.bin`, `test/menu/gaya/msg_gaya_female.bin`, `test/menu/gaya/msg_gaya_male.bin`.
