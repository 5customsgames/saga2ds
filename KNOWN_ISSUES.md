# Problèmes connus et limitations

## Bloquants / Outils absents de l'environnement

1. **Aucun émulateur Nintendo DS installé (`melonDS` / `DeSmuME`)**
   - Conséquence : la ROM PoC `work/build/saga2_fr_alpha04_poc.nds` a été vérifiée par réouverture binaire et suite de tests automatisés, mais **n'a pas encore été lancée ni validée visuellement en émulation**.
   - Action requise : tester manuellement la ROM PoC dans `melonDS` (vérifier notamment le rendu des caractères `0x8540..0x856C` dans `iwa_min.NFTR` et `system.NFTR`, et l'affichage de `(主人公名)`).

2. **`xdelta3` non installé dans `PATH`**
   - Conséquence : aucun patch `.xdelta` n'est encore généré automatiquement dans `/patches`.
   - Action requise : installer `xdelta3` ou fournir le chemin vers l'exécutable.

## Points techniques à investiguer (non bloquants pour PoC)

3. **Extraction `arm9.bin`, `overlay_0001.bin` et `overlay_0004.bin` non encore automatisée**
   - Les 32 régions diff JP/EN d'ARM9, les messages de combat d'Overlay 1 (`0x037FE4..0x038108`) et le clavier de saisie d'Overlay 4 (`0x0202E0..0x0206A1`) sont repérés, mais l'extracteur/réinséreur dédié reste à développer en `Alpha 05`.

4. **Ressources graphiques localisées en EN (37 fichiers `NCGR`/`NCLR`/`NSCR`)**
   - Non encore exportées en PNG ni traduites (`data/0_title`, `data/bgd`, `data/menu/bg1`, `data/menu/bg2`, `data/menu/logo`).

5. **Qualité visuelle à affiner dans `system.NFTR` (9×9)**
   - Les majuscules accentuées (`É`, `À`, `Ê`, etc.) touchent la ligne supérieure de la cellule 9×9 ; vérifier en jeu si le rendu est lisible ou s'il faut réduire légèrement la hauteur de corps des majuscules accentuées.
   - Sur `btl88.NFTR` (8×8), vérifier le rendu exact des couleurs de contour (palette en jeu).

6. **Validation du comportement du moteur sur `0x85xx`**
   - `0x85` est un octet de tête Shift-JIS standard, mais son passage effectif dans le parseur de texte du jeu (et le retour à la ligne automatique) doit être confirmé dans `melonDS` avant toute traduction massive.

7. **Fichiers candidats non indexés à auditer**
   - `data/event/team_name_table.bin`, `test/menu/gaya/msg_gaya_female.bin`, `test/menu/gaya/msg_gaya_male.bin`.
