# Journal des modifications — SaGa 2 FR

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
