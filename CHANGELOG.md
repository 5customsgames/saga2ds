# Journal des modifications — SaGa 2 FR

## Beta 03 (Écran titre FR, intro défilante FR, bannière propre, audit crédits `ov2`) — 2026-12-21
- **Écran titre (`data/0_title/op_logo.{NCGR,NSCR}`)** : logo français généré en 8bpp (`SaGa 2 / La légende des reliques / GODDESS OF DESTINY`, palette d'origine, `89` tuiles uniques, `6 208` B).
- **Intro défilante (`data/0_title/op_txt.{NCGR,NSCR}`)** : texte d'ouverture traduit fidèlement du japonais en 4bpp (`400` tuiles uniques, `13 376` B, même taille que EN).
- **Bannière Nintendo DS** : retrait de la mention `(PoC)` et titre **`SaGa 2 : La légende des reliques`** dans `tools/rebuild_rom.py`.
- **Audit des crédits de fin (`overlay_0002.bin`)** : confirmé **100 % identique entre JP et EN** (`171 584` B) ; les titres de postes (`Staff`, `Producer`, `Senior Producer`, `Executive Producer`, `Character Designer`, `Director`, `Composer`, `Musicians`, `Sound Design`, `Special Thanks`, etc.) sont déjà en anglais dans la ROM japonaise d'origine.
- **Tests automatisés** : `10 / 10 OK` (`0,196s`).
- ROM `work/build/saga2_fr_beta03.nds` (`126 778 056` B, SHA-256 : `8323C132EAF340C2ECA1DD250AF0350CB308F79D7E8004EC2E9B53069136E492`).
- Patch `patches/saga2_fr_beta03.xdelta` (`304 057` B, vérifié bit-à-bit).

## Beta 02 (Audit exhaustif des textes & zones suspectes) — 2026-12-21
- Audit complet documenté dans [docs/AUDIT_BETA02.md](docs/AUDIT_BETA02.md).
- `tools/audit_texts.py` mis à jour pour exclure les balises variables légitimes `(主人公名）`, `(仲間名１)`, `(仲間名２)`, `(仲間名３)` → **`0` résidu japonais réel**.
- Classification des 3 fichiers non indexés : `data/event/team_name_table.bin` (*zone à investiguer*, non modifié par EN) et `data/test/menu/gaya/msg_gaya_{female,male}.bin` (*faux positifs / tests inutilisés*).
- Inventaire complet des 37 fichiers graphiques (`NCGR`/`NCLR`/`NSCR`) modifiés par le patch EN.

## Beta 01 (100 % des textes structurés identifiés !) — 2026-12-21
- Traduction complète de `data/msg/MUESE1.mst` (**786 / 786** — Alpha 23 : Calliope, Polynia, Eutère, Melmene ; correction EN `今、開けるよ！` ≠ *"hear"*, `緑色のこおに` = petit oni vert, terminologie **`Robot`**) et `data/msg/SUBEVENT6.mst` (**1 027 / 1 027** — Beta 01 : Bugyô / correction `Bugyン`, Donjon final, gobelin, 9 Joyaux).
- **100 % des 471 fichiers textuels structurés et exécutables sont désormais traduits** (`0` fichier restant) :
  - `DMST` : **`12 361 / 12 361`**
  - `MSB` : **`477 / 477`**
  - `DNGC` : **`6 908 / 6 908`** (`696` `skipped`)
  - `DCPB` : **`1 202 / 1 202`** (`3 893` clés moteur `skipped`)
  - `BIN` : **`69 / 69`**
  - `exec_strings` : **`52` traduits**, **`30` `skipped`**
- Total actif : **21 069 chaînes françaises** (**`21 017`** structurées = `84,37 %` du total brut incluant les 3 893 clés moteur `DCPB` protégées, soit **100 % des chaînes joueur visibles**).
- Tests : `10 / 10 OK`.
- ROM `work/build/saga2_fr_beta01.nds` (`126 780 104` B, SHA-256 : `7F4FBBB4F66A6D9C2E90121FAD9FD5D1635194A7FABA12CDD9ACF512465FD2B7`).
- Patch `patches/saga2_fr_beta01.xdelta` (`292 442` B, vérifié bit-à-bit).

## Alpha 22 (SUBEVENT5) — 2026-12-21
- Traduction complète de `data/msg/SUBEVENT5.mst` (**688 / 688** — tempête du désert, Ruines des Géants, Base d’Ashura, sirène, égouts ; correction EN `まさか、そうそうお宝が見つかるかよ！`).
- Total actif : **19 256 chaînes françaises** (**`19 204`** structurées = **`77,09 %`** + `46` ARM9 + `6` OV1) sur **470 fichiers** reconstruits.
- Audit : **`469` fichiers complets**, **`2` fichiers optionnels restants** (`MUESE1`, `SUBEVENT6`).
- Tests : `10 / 10 OK` (`0,206s`).
- ROM `work/build/saga2_fr_alpha22.nds` (`126 793 416` B, SHA-256 : `9CD58C107B622C29A1C7D0D12F9025A52A0B3257650690E3B30D1238A6C51351`).
- Patch `patches/saga2_fr_alpha22.xdelta` (`272 842` B, vérifié bit-à-bit).

## Alpha 21 (SUBEVENT4, SUBEVENT8) — 2026-12-21
- Traduction complète de `data/msg/SUBEVENT4.mst` (**636 / 636** — Dieu Dragon, Haniwa / correction `dogヴ` → `dogû`, trésor d’Ashura) et `data/msg/SUBEVENT8.mst` (**657 / 657** — sosie du père, boîte noire, Larme lunaire).
- Total actif : **18 568 chaînes françaises** (**`18 516`** structurées = **`74,33 %`** + `46` ARM9 + `6` OV1) sur **469 fichiers** reconstruits.
- Audit : **`468` fichiers complets**, **`3` fichiers optionnels restants** (`SUBEVENT5`, `MUESE1`, `SUBEVENT6`).
- Tests : `10 / 10 OK` (`0,208s`).
- ROM `work/build/saga2_fr_alpha21.nds` (`126 802 120` B, SHA-256 : `ACD5075EDE00928CE2051558FA66C2B21F2EABE66DF8C09C454135D1D7AEF5D5`).
- Patch `patches/saga2_fr_alpha21.xdelta` (`264 365` B, vérifié bit-à-bit).

## Alpha 20 (SUBEVENT7, SUBEVENT1) — 2026-12-21
- Traduction complète de `data/msg/SUBEVENT7.mst` (**585 / 585** — Cristal solaire / Kai / Éclat de météore) et `data/msg/SUBEVENT1.mst` (**632 / 632** — Gardiens / Père / prison d’Ashura).
- Correction automatique de 5 occurrences de la balise variable `(主人公名)` dans `SUBEVENT1.mst`.
- Total actif : **17 275 chaînes françaises** (**`17 223`** structurées = **`69,14 %`** + `46` ARM9 + `6` OV1) sur **467 fichiers** reconstruits.
- Audit : **`466` fichiers complets**, **`5` fichiers optionnels restants** (`MUESE1`, `SUBEVENT4`, `SUBEVENT5`, `SUBEVENT6`, `SUBEVENT8`).
- Tests : `10 / 10 OK` (`0,207s`).
- ROM `work/build/saga2_fr_alpha20.nds` (`126 828 744` B, SHA-256 : `41D39FF00B502F7E714D4F9E8C0BBB109F70A15159CC19A9EC7D645DB032DA3B`).
- Patch `patches/saga2_fr_alpha20.xdelta` (`246 408` B, vérifié bit-à-bit).

## Alpha 19 (SUBEVENT9, SUBEVENT2) — 2026-12-21
- Traduction complète de `data/msg/SUBEVENT9.mst` (**504 / 504** — Livre de 0 / Encensoir perle de Lin) et `data/msg/SUBEVENT2.mst` (**524 / 524** — séismes & note des Gardiens / Rônin ; correction EN `肉が落ちた` ≠ *"dropped some weight"*).
- Total actif : **16 058 chaînes françaises** (**`16 006`** structurées = **`64,26 %`** + `46` ARM9 + `6` OV1) sur **465 fichiers** reconstruits.
- Audit : **`464` fichiers complets**, **`7` fichiers optionnels restants** (`MUESE1`, `SUBEVENT1`, `SUBEVENT4..8`).
- Tests : `10 / 10 OK` (`0,204s`).
- ROM `work/build/saga2_fr_alpha19.nds` (`126 843 080` B, SHA-256 : `6B755C610E46B326760FB7C7AF9656D6A7C4E2ACE7CFB7A68BF4EDC21C39FAFF`).
- Patch `patches/saga2_fr_alpha19.xdelta` (`228 962` B, vérifié bit-à-bit).

## Alpha 18 (SUBEVENT11, SUBEVENT3) — 2026-12-21
- Traduction complète de `data/msg/SUBEVENT11.mst` (**452 / 452**) et `data/msg/SUBEVENT3.mst` (**557 / 557**).
- Total actif : **15 030 chaînes françaises** (**`14 978`** structurées = **`60,13 %`** + `46` ARM9 + `6` OV1) sur **463 fichiers** reconstruits.
- Audit : **`462` fichiers complets**, **`9` fichiers optionnels restants** (`MUESE1`, `SUBEVENT1`, `SUBEVENT2`, `SUBEVENT4..9`).
- Tests : `10 / 10 OK` (`0,207s`).
- ROM `work/build/saga2_fr_alpha18.nds` (`126 846 152` B, SHA-256 : `1FCCB27556E05D4EF60197A9C8F8B83BE298D31D10DC875D7DEA2F94E84F7AD0`).
- Patch `patches/saga2_fr_alpha18.xdelta` (`209 171` B, vérifié bit-à-bit).

## Alpha 17 (MUESE3, SUBEVENT10) — 2026-12-21
- Traduction complète de `data/msg/MUESE3.mst` (**341 / 341** — Leïo, Erato, Uranie & les trois Moires) et `data/msg/SUBEVENT10.mst` (**399 / 399** — quête de Rônin / `Fusatsu-no-Tenkûmaru`).
- Total actif : **14 021 chaînes françaises** (**`13 969`** structurées = **`56,08 %`** + `46` ARM9 + `6` OV1) sur **461 fichiers** reconstruits.
- Audit : **`460` fichiers complets**, **`11` fichiers optionnels restants**.
- Tests : `10 / 10 OK` (`0,206s`).
- ROM `work/build/saga2_fr_alpha17.nds` (`126 864 584` B, SHA-256 : `4A62D7BEE2CCBFD7CEADE6D35B30BA779A61B28A0DD7F501B9719D300A51F9C4`).
- Patch `patches/saga2_fr_alpha17.xdelta` (`200 883` B, vérifié bit-à-bit).

## Alpha 16 (100 % du scénario principal !) — 2026-12-21
- Traduction complète de `data/msg/world_009.mst` (**437 / 437** — Edo : Otama, Denpachi, Rônin, Echigoya, Shogun, Ôgosho, Tenchû-Gumi ; correction des glyphes cassés EN `Rンnin`, `Shンgun`, `Bugyン`, `Tenchヴ-Gumi`) et `data/msg/world_001.mst` (**585 / 585** — Monde 1 : Maître, Mère, Ville du Départ, Temple d’Isis, Kai, Base d’Ashura, Pilier céleste).
- **100 % des 15 fichiers `world_000.mst` → `world_014.mst` du scénario principal sont désormais traduits en français !**
- **100 % `MSB`, `BIN`, `DCPB`, `exec_strings` et `DNGC` déjà terminés.**
- Total actif : **13 281 chaînes françaises** (**`13 229`** structurées = **`53,11 %`** + `46` ARM9 + `6` OV1) sur **459 fichiers** reconstruits.
- Audit : **`458` fichiers complets**, **`13` fichiers optionnels restants** (`MUESE1/3`, `SUBEVENT1..11`). Les 3 détections de `audit_texts.py` sont les balises variables valides `(仲間名１)`, `(仲間名２)`, `(仲間名３)` dans `world_001.mst`.
- Tests : `10 / 10 OK` (`0,214s`).
- ROM `work/build/saga2_fr_alpha16.nds` (`126 872 264` B, SHA-256 : `34AFDC50B070E5A7475C6E80648B43ADB7AAEB5F972AB1980749F21B8269404B`).
- Patch `patches/saga2_fr_alpha16.xdelta` (`191 092` B, vérifié bit-à-bit).

## Alpha 15 (world_007, world_013 — Vénus & fin du jeu) — 2026-12-21
- Traduction complète de 2 fichiers `DMST` majeurs (**+824 entrées**) :
  - `data/msg/world_007.mst` (**411 / 411** — Monde de Vénus, Olivia, Anthony & Julius),
  - `data/msg/world_013.mst` (**413 / 413** — Final d’Apollon, Déesse, Système de défense final & fin du jeu).
- Total actif : **12 259 chaînes françaises** (**`12 207`** structurées = **`49,00 %`** + `46` ARM9 + `6` OV1) sur **457 fichiers** reconstruits.
- Audit : **`456` fichiers complets**, **`15` fichiers `DMST` restants**, **`0` résidu japonais**.
- Tests : `10 / 10 OK` (`0,202s`).
- ROM `work/build/saga2_fr_alpha15.nds` (`126 875 848` B, SHA-256 : `CD19B4A9BC9C231891AF3C676134DBB8DA625132C03261DFE313A45930A554AB`).
- Patch `patches/saga2_fr_alpha15.xdelta` (`180 452` B, vérifié bit-à-bit).

## Alpha 14 (world_012, world_005, world_003, world_004) — 2026-12-21
- Traduction complète de 4 fichiers `DMST` majeurs (**+960 entrées**) :
  - `data/msg/world_012.mst` (**223 / 223** — Apollon & révélation de la 78e Relique),
  - `data/msg/world_005.mst` (**225 / 225** — Ville et base secrète des Gardiens),
  - `data/msg/world_003.mst` (**243 / 243** — Ville des Géants & retrouvailles avec Père),
  - `data/msg/world_004.mst` (**269 / 269** — Temple d’Apollon, Ville de Lin & Grotte de la montagne).
- Correction validée automatiquement : suppression d'une balise `(主人公名)` absente du japonais dans `world_004.mst:0037:03`.
- Total actif : **11 435 chaînes françaises** (**`11 383`** structurées = **`45,70 %`** + `46` ARM9 + `6` OV1) sur **455 fichiers** reconstruits.
- Audit : **`454` fichiers complets**, **`17` fichiers `DMST` restants**, **`0` résidu japonais**.
- Tests : `10 / 10 OK` (`0,202s`).
- ROM `work/build/saga2_fr_alpha14.nds` (`126 876 872` B, SHA-256 : `316C79EF2D6D91AC49F396EFBBB5F218A4D4DE27C928ECAEB40A066CE1665015`).
- Patch `patches/saga2_fr_alpha14.xdelta` (`172 257` B, vérifié bit-à-bit).

## Alpha 13 (MUESE2, world_011, world_006, world_008) — 2026-12-21
- Traduction complète de 4 fichiers `DMST` (**+745 entrées**) :
  - `data/msg/MUESE2.mst` (**168 / 168** — Thalie & Repsira),
  - `data/msg/world_011.mst` (**181 / 181** — Odin & Palais du Valhalla),
  - `data/msg/world_006.mst` (**197 / 197** — Lin, Père & Ninja),
  - `data/msg/world_008.mst` (**199 / 199** — Course de dragons d’Apollon).
- Total actif : **10 475 chaînes françaises** (**`10 423`** structurées = **`41,84 %`** + `46` ARM9 + `6` OV1) sur **451 fichiers** reconstruits.
- Audit : **`450` fichiers complets**, **`21` fichiers `DMST` restants**, **`0` résidu japonais**.
- Tests : `10 / 10 OK` (`0,205s`).
- ROM `work/build/saga2_fr_alpha13.nds` (`126 879 432` B, SHA-256 : `D0E1BB9FA1A334DBCFC342A89E65783B2C8D6EE0C459C9F5E766AE845C8F9440`).
- Patch `patches/saga2_fr_alpha13.xdelta` (`161 499` B, vérifié bit-à-bit).

## Alpha 12 (SUBEVENT12, world_014, tutorial, world_002) — 2026-12-21
- Traduction complète de 4 fichiers `DMST` (**+442 entrées**) :
  - `data/msg/SUBEVENT12.mst` (**58 / 58**),
  - `data/msg/world_014.mst` (**88 / 88**),
  - `data/msg/tutorial.mst` (**132 / 132**, terminologie **`Robot`**),
  - `data/msg/world_002.mst` (**164 / 164**, correction du bug EN `氷のマギ` traduit « Flame Magi » → **`Magi Glace`**).
- Total actif : **9 730 chaînes françaises** (**`9 678`** structurées = **`38,85 %`** + `46` ARM9 + `6` OV1) sur **447 fichiers** reconstruits.
- Audit : **`446` fichiers complets**, **`25` fichiers `DMST` restants**, **`0` résidu japonais**.
- Tests : `10 / 10 OK` (`0,205s`).
- ROM `work/build/saga2_fr_alpha12.nds` (`126 880 968` B, SHA-256 : `EECE7D6BA89EC921F944EB7E704CE117357C504AC9947A6AE91EF06A63D6915F`).
- Patch `patches/saga2_fr_alpha12.xdelta` (`151 253` B, vérifié bit-à-bit).

## Alpha 11 (100 % DNGC !) — 2026-12-21
- Traduction complète des **4 derniers fichiers `DNGC`** :
  - `data/event/subevent_message.bin` (**810 / 810**, 475 clés uniques).
  - `data/chara/chara_help.bin` (**903 / 903**, 569 clés uniques, terminologie **`Robot`**).
  - `data/item/item_chain_word.bin` (**623 / 623**, fragments FR demi-chasse propres).
  - `data/item/item_help.bin` (**1 484 / 1 484**, 1 170 clés uniques, corrections des glyphes cassés EN : `Lævateinn`, `Mjöllnir`, `Seiryû`, `Tenkûmaru`).
- **100 % des formats hors `DMST` sont désormais terminés** : `MSB`, `BIN`, `DCPB`, `exec_strings`, **`DNGC` (`6 908` traduits, `696` `skipped`, `0` restant)**.
- Total actif : **9 288 chaînes françaises** (**`9 236`** structurées = **`37,08 %`** + `46` ARM9 + `6` OV1) sur **443 fichiers** reconstruits.
- Audit : **`442` fichiers complets**, **`29` fichiers restants** (tous `DMST`), **`0` résidu japonais**.
- Tests : `10 / 10 OK` (`0,207s`).
- ROM `work/build/saga2_fr_alpha11.nds` (`126 883 016` B, SHA-256 : `403598397A063B5D72FBE016B9E5FF73AA61835EF6F4BA652BBD62BB365B4FE7`).
- Patch `patches/saga2_fr_alpha11.xdelta` (`142 362` B, vérifié bit-à-bit).

## Alpha 10 (NPC_msg, Sraim, world_010 + audit) — 2026-12-21
- Traduction complète de `data/msg/NPC_msg.mst` (51/51), `data/msg/Sraim.mst` (97/97) et `data/msg/world_010.mst` (39/39).
- Finalisation de `exec_strings` : `arm9:0x04EC30` (`【%s】`) marqué `skipped` → **`0` entrée restante** dans `arm9.bin` / `overlay_0001.bin`.
- Audit automatisé (`tools/audit_texts.py`) : **`438` fichiers complets**, **`33` fichiers restants**, **`0` résidu japonais** dans les chaînes FR.
- Total actif : **5 468 chaînes françaises** (**`5 416`** structurées = **`21,74 %`** + `46` ARM9 + `6` OV1) sur **439 fichiers** reconstruits.
- ROM `work/build/saga2_fr_alpha10.nds` (`126 884 040` B, SHA-256 : `CEB5BDDC04D3595956C2F89BF12423BC8072D7E644842BE24D9BC8411361CCFB`).
- Patch `patches/saga2_fr_alpha10.xdelta` (`105 218` B, vérifié bit-à-bit).

## Alpha 09 (100 % chain_help.bin) — 2026-12-21
- Traduction complète de `data/item/chain_help.bin` (**722 / 722**, 343 noms d'attaques en Chaîne uniques, convertis en français demi-chasse propre).
- Total actif : **5 281 chaînes françaises** (**`5 229`** structurées = **`20,99 %`** + `46` ARM9 + `6` OV1) sur **436 fichiers** reconstruits.
- ROM `work/build/saga2_fr_alpha09_chain.nds` (`126 888 648` B, SHA-256 : `9ED22D197472C34357EAC547F6FA67C4496CBEFC3B453C678938FE27FAC8B8EB`).
- Patch `patches/saga2_fr_alpha09_chain.xdelta` (`100 034` B, vérifié bit-à-bit).

## Alpha 08 (100 % field_help.bin) — 2026-12-21
- Traduction complète de `data/field/field_help.bin` (**818 / 818**, 0 caractère japonais résiduel).
- Patch `patches/saga2_fr_alpha08_field.xdelta` (`95 993` B, vérifié bit-à-bit).

## Alpha 07 (100 % DCPB) — 2026-12-21
- Traduction par clé japonaise unique de **100 % des chaînes joueur visibles dans `DCPB` (`.scripb`)** : **+1 202 entrées** traduites (`3 893` chemins/signaux moteur protégés en `skipped`), avec correction des décalages d'index et dates Excel présents dans le patch EN (`4-1` → `1-Apr`, `魂の暗域` ≠ `Castle of Fate`, `Fusatsu-no-Tenkûmaru`, `Ryûjin`).
- Total actif : **3 741 chaînes françaises** (**`3 689`** structurées = **`14,81 %`** + `46` ARM9 + `6` OV1) sur **434 fichiers** reconstruits.
- ROM `work/build/saga2_fr_alpha07_dcpb.nds` (`126 881 992` B, SHA-256 : `F618ACEEEFF36AF049A8527A182FBD50171ABF47CCB8B9DECCFF30ABF1E3E7A7`).
- Patch `patches/saga2_fr_alpha07_dcpb.xdelta` (`92 895` B, vérifié bit-à-bit).

## Alpha 06 (lot 2) — 2026-12-21
- Traduction complète de `data/event/memo_message.bin` (294/294).
- Total actif : **2 467 chaînes françaises** (`2 415` structurées + `46` ARM9 + `6` OV1) sur **36 fichiers** (`9,69 %` des textes structurés).
- ROM `work/build/saga2_fr_alpha06_lot2.nds` (`126 883 528` B, SHA-256 : `FE3155743F2C859477B14200438B975617CD40F2D46B6BF0037DB6299FB0015F`).
- Patch `patches/saga2_fr_alpha06_lot2.xdelta` (`59 259` B, vérifié bit-à-bit).

## Alpha 06 (lot 1) — 2026-12-21
- Terminologie : remplacement global **`Méca` → `Robot`** (`msb`, `dngc`, `bin_tables` et `GLOSSARY.md` validé).
- Traduction complète de `data/event/tutorial_sub_help.bin` (72/72) et `data/event/mainevent_message.bin` (318/318, correction des glyphes cassés du patch EN : `Tenchû-Gumi`, `Rônin`, `Shogun`, `Ôgosho`, `magistrat`).
- Total actif : **2 173 chaînes françaises** (`2 121` structurées + `46` ARM9 + `6` OV1) sur **35 fichiers**.
- ROM `work/build/saga2_fr_alpha06_lot1.nds` (`126 881 480` B, SHA-256 : `CA046726CAAEF3B8D939EC197838C3458B8ED344020731F84D305816553970C8`).
- Patch `patches/saga2_fr_alpha06_lot1.xdelta` (`54 978` B, vérifié bit-à-bit).

## Alpha 05 (lots 3 → 10) — 2026-12-21
- Traduction complète et validation de **+1 184 nouvelles chaînes** (`1 731` structurées + `46` ARM9 + `6` Overlay 1 = **1 783 chaînes actives** sur **33 fichiers**) :
  - **Lot 3** : `meatdic_race.bin` (44), `charamake_chara_help.bin`, `charamake_group_help.bin`, `mainevent_title.bin` (38), `memo_title.bin` (16), `volunteer_top_help.bin` (3).
  - **Lot 4** : `map_ability_help.bin` (19), `map_ability_help_up.bin` (19), `moirai_chain_help.bin` (8), `moirai_help.bin` (9), `unique_help.bin` (12 non vides).
  - **Lot 5** : `subevent_title.bin` (71 — correction du glyphe cassé `Bugyン` → `magistrat`), `subevent_title_close.bin` (71), `tutorial_main_help.bin` (12).
  - **Lot 6** : `meatdic_race_help.bin` (44), `team_name_help.bin` (37).
  - **Lot 7** : `world_000.mst` intégral (6 variantes raciales respectées).
  - **Lot 8** : `LDS_msg.mst`, `PartyChat.mst`, `System_msg.mst` (terminologie Reliques harmonisée).
  - **Lot 9** : `Apollon.mst` intégral, `Gimmick_msg.mst` intégral.
  - **Lot 10** : adaptation du clavier de nommage **`overlay_0004.bin`** (layout latin).
- ROM `work/build/saga2_fr_alpha05_lot10.nds` (`126 879 944` B, SHA-256 : `2A6B23B14AE1035483F51CE15ED03C9438306C8AD5081E334D1FB59F9428D383`).
- Patch `patches/saga2_fr_alpha05_lot10.xdelta` (`48 760` B, vérifié bit-à-bit).

## Alpha 05 (lot 2) — 2026-12-21
- Traduction complète de **100 % des fichiers `MSB` (`477 / 477`)** :
  - `data/msg/chara_type_name.msb` (76/76 — corrections des glyphes cassés du patch EN comme `Rônin` / `Ôgosho`)
  - `data/msg/warning_static_msg.msb` (58/58)
  - `data/msg/camp_static_msg.msb` (153/153)
  - `data/msg/btl_static_msg.msb` (150/150)
- Traduction et réinsertion sécurisée de **46 chaînes UI/combat dans `arm9.bin`** (états, buffs/debuffs, joueurs 1–4, combats finaux, commandes).
- Total actif : **599 chaînes françaises** (`547` structurées + `46` ARM9 + `6` Overlay 1).
- ROM `work/build/saga2_fr_alpha05_lot2.nds` (`126 877 384` B, SHA-256 : `654DCF90913AB7F4FBECE640C4D2D7A18AE8B7CC926A7643E2F33704C9F75C62`).
- Patch `patches/saga2_fr_alpha05_lot2.xdelta` (`34 577` B, vérifié bit-à-bit).

## Alpha 05 (lot 1) — 2026-12-21
- Cartographie exacte des `58` pointeurs de chaînes repointés dans `arm9.bin`, des `24` chaînes d'`overlay_0001.bin` et de la grille clavier d'`overlay_0004.bin` (`tools/inspect_exec_strings.py`, `reports/exec_strings_map.json`).
- Création de `tools/exec_strings.py` (extraction + réinsertion sécurisée par pool de chaînes réutilisable, sans dépassement mémoire).
- Création de `tools/edit_translations.py` (stats, filtrage, export/import CSV UTF-8).
- Polissage `tools/nftr_tool.py` (`+1 px` de chasse sur `Æ`/`Œ`, recentrage de `î`/`ï`).
- Traduction française complète de :
  - `data/item/legend_name.bin` (30/30 Reliques)
  - `data/sound/sound_musicbox.bin` (25/25 pistes)
  - `data/msg/fld_static_msg.msb` (34/34 messages de terrain/boutique/auberge)
  - `overlay_0001.bin` (6/6 messages de fin de combat)
  - `data/msg/world_000.mst:0002:00` (dialogue d'ouverture naturel)
- Génération et vérification bit-à-bit de `patches/saga2_fr_alpha05.xdelta` (`29 668` B, ROM cible SHA-256 : `47AAEB079B45AE1D891F4C8B804E28FCF5748873915DB237184C931CCFF4E4B1`).

## Alpha 04 (PoC — validé en émulation sur `iwa_min.NFTR`) — 2026-12-21
- **Validation réelle en émulation** (capture utilisateur) : les caractères français `0x8540..0x856C` passent nativement dans le moteur du jeu (`Garde cette Relique « sacrée » : àâäæçéèêëîïôöœùûüÿ ÀÂÄÆÇÉÈÊËÎÏÔÖ`). Aucun crash ni corruption.
- Notes visuelles relevées pour polissage : `+1 px` de chasse sur `Æ`/`Œ` et recentrage léger des trémas sur `ï`/`ÿ`.
- Ajout de `tools/make_patch.py` et génération du patch `patches/saga2_fr_alpha04_poc.xdelta` (`12 129` B, SHA-256 : `09A196CE46EBED177DC248A9EAAE4DA508453244F220FA8A1273D4F4CCA9875A`), réappliqué sur la ROM JP et vérifié bit-à-bit (`verified_exact: true`).
- Ajout de la table d'encodage française Shift-JIS étendue (`glossary/fr_charmap.json`, plage `0x8540..0x856C`, 45 caractères).
- Développement de `tools/nftr_tool.py` (parseur/reconstructeur `NFTR` exact bit-à-bit, correction de l'alignement `FNIF` à 20 octets, composition des glyphes accentués et génération d'aperçus PNG).
- Génération de `fonts/iwa_min.NFTR`, `fonts/system.NFTR` et `fonts/btl88.NFTR` (+45 glyphes FR chacune).
- Création de `tools/rebuild_rom.py` (validation encodage, glyphes, codes `%`/`<0xXX>`, variables `(主人公名)`, limites fixes `BIN`, réinsertion, bannière FR, vérification de réouverture NDS).
- Création de `tools/poc_french_test.py` : 37 chaînes françaises injectées dans `work/build/saga2_fr_alpha04_poc.nds` (SHA-256 : `ECBBF55902C9D3B0118B33D4C01935394398011BD756DDBF4A2CA084C66E935F`).
- Validation de la suite `tests/test_roundtrip.py` (`10/10 OK`).
- Génération des rapports et de la documentation complète.

## Alpha 01–03 — 2026-12-21
- Inventaire SHA-256 des archives et ROMs JP/EN.
- Extraction intégrale du NitroFS (`6 176` entrées FAT, `0` non référencé) et diff JP/EN (`509` fichiers modifiés, `arm9`, `overlay 1`, `overlay 4`).
- Vérification bit-à-bit des formats `DMST` (38), `MSB` (6), `DNGC` (26), `DCPB` (578) et `BIN` (2) : `650/650` round-trip OK.
- Extraction complète des **25 606 slots** (**24 910 non vides** JA) avec identifiants stables dans `/extracted` et `/translations`.
