# Feuille de route — SaGa 2 FR

- [x] **Alpha 01** : Inventaire des ROMs, empreintes SHA-256, extraction intégrale NitroFS (`6 176` entrées FAT), comparaison JP vs EN, cartographie ARM9 / Overlays / polices.
- [x] **Alpha 02** : Reverse-engineering exact et extraction de tous les textes structurés (`DMST`, `MSB`, `DNGC`, `DCPB`, `BIN` — **25 606 slots / 24 910 non vides**).
- [x] **Alpha 03** : Chaîne complète de réinsertion, recalcul automatique des pointeurs, reconstruction NDS et tests automatisés (`650/650` fichiers round-trip bit-à-bit, `10/10` tests OK).
- [x] **Alpha 04** : Intégration complète des 45 glyphes français/typographiques dans `iwa_min.NFTR`, `system.NFTR` et `btl88.NFTR` (plage `0x8540..0x856C`), génération de la ROM PoC (`saga2_fr_alpha04_poc.nds`) et du patch **`patches/saga2_fr_alpha04_poc.xdelta` (vérifié bit-à-bit)**. Rendu validé en émulation sur `iwa_min.NFTR` (`world_000.mst`). Reste : validation visuelle `system.NFTR` / `btl88.NFTR` en jeu.
- [ ] **Alpha 05** : Extracteur/réinséreur dédié pour `arm9.bin`, `overlay_0001.bin` et `overlay_0004.bin` (clavier français avec accents) + outil d'édition JSON/CSV + traduction progressive (UI, objets, compétences, monde 0 → monde 14).
- [ ] **Alpha 06+** : Traduction des 37 ressources graphiques (`NCGR`/`NCLR`/`NSCR`), quêtes secondaires, musées et scripts `DCPB`.
- [ ] **Beta 01** : Totalité des textes identifiés traduite et réinsérée.
- [ ] **Beta 02** : Audit exhaustif des textes manquants (chaînes JP/EN résiduelles, routines d'affichage, `team_name_table.bin`, textures 3D éventuelles).
- [ ] **Beta 03** : Corrections techniques, linguistiques, césures et ajustements visuels des polices.
- [ ] **RC** : Validation approfondie en émulateur (démarrage → fin du jeu, sauvegardes, combats, événements secondaires).
- [ ] **Version 1.0** : Traduction finale validée + patch `xdelta3` publié + rapport final.
