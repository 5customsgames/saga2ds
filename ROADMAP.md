# Feuille de route — SaGa 2 FR

- [x] **Alpha 01** : Inventaire des ROMs, empreintes SHA-256, extraction intégrale NitroFS (`6 176` entrées FAT), comparaison JP vs EN, cartographie ARM9 / Overlays / polices.
- [x] **Alpha 02** : Reverse-engineering exact et extraction de tous les textes structurés (`DMST`, `MSB`, `DNGC`, `DCPB`, `BIN` — **25 606 slots / 24 910 non vides**).
- [x] **Alpha 03** : Chaîne complète de réinsertion, recalcul automatique des pointeurs, reconstruction NDS et tests automatisés (`650/650` fichiers round-trip bit-à-bit, `10/10` tests OK).
- [x] **Alpha 04** : Intégration complète des 45 glyphes français/typographiques dans `iwa_min.NFTR`, `system.NFTR` et `btl88.NFTR` (plage `0x8540..0x856C`), génération de la ROM PoC (`saga2_fr_alpha04_poc.nds`) et du patch **`patches/saga2_fr_alpha04_poc.xdelta` (vérifié bit-à-bit)**. Rendu validé en émulation sur `iwa_min.NFTR` (`world_000.mst`). Reste : validation visuelle `system.NFTR` / `btl88.NFTR` en jeu.
- [x] **Alpha 05 (lot 1)** : Extracteur/réinséreur `arm9.bin` + `overlay_0001.bin` (`tools/exec_strings.py`), outil d'édition CSV/JSON (`tools/edit_translations.py`), polissage `iwa_min.NFTR` (`Æ`/`Œ`/`î`/`ï`), traduction intégrale des 30 Reliques (`legend_name.bin`), 25 titres musicaux (`sound_musicbox.bin`), 34 messages de terrain (`fld_static_msg.msb`), 6 races (`chara_race_name.msb`), 6 messages de fin de combat (`overlay_0001.bin`) et ouverture `world_000.mst`. Patch `patches/saga2_fr_alpha05.xdelta` vérifié bit-à-bit.
- [x] **Alpha 05 (lot 2)** : **100 % des fichiers `MSB` (`477 / 477`)** traduits (`chara_race_name`, `chara_type_name`, `fld_static_msg`, `warning_static_msg`, `camp_static_msg`, `btl_static_msg`) + **46 chaînes UI/combat `arm9.bin`** repointées sans dépassement. Patch `patches/saga2_fr_alpha05_lot2.xdelta` vérifié bit-à-bit.
- [ ] **Alpha 05 (lot 3)** : Clavier `overlay_0004.bin`, `meatdic_race.bin` (44), `world_000.mst`, `charamake_*_help.bin` et premiers lots `DNGC` (`item_help`, `chara_help`, `mainevent_*`).
- [ ] **Alpha 06+** : Traduction des 37 ressources graphiques (`NCGR`/`NCLR`/`NSCR`), quêtes secondaires, musées et scripts `DCPB`.
- [ ] **Beta 01** : Totalité des textes identifiés traduite et réinsérée.
- [ ] **Beta 02** : Audit exhaustif des textes manquants (chaînes JP/EN résiduelles, routines d'affichage, `team_name_table.bin`, textures 3D éventuelles).
- [ ] **Beta 03** : Corrections techniques, linguistiques, césures et ajustements visuels des polices.
- [ ] **RC** : Validation approfondie en émulateur (démarrage → fin du jeu, sauvegardes, combats, événements secondaires).
- [ ] **Version 1.0** : Traduction finale validée + patch `xdelta3` publié + rapport final.
