# SaGa 2 – Legend of the Relics: Goddess of Destiny (Traduction Française)

Projet de localisation française professionnelle, outillée et reproductible de **SaGa 2 Hihou Densetsu: Goddess of Destiny** sur Nintendo DS (`CSGJ`).

> [!IMPORTANT]
> Ce dépôt **ne contient aucune ROM** (originale ou modifiée) ni aucune ressource propriétaire intégrale extraite. Il héberge uniquement les outils Python, les métadonnées/tables de traduction, la documentation technique, les tests automatisés et (à terme) les patchs `xdelta3`.

## État actuel

- **Version courante** : `Beta 03` — **21 069 chaînes françaises actives** (`21 017` structurées = **100 % des textes joueur visibles**) + **logo titre FR (`op_logo`)** + **intro défilante FR (`op_txt`)** + **bannière NDS propre** + clavier latin `overlay_0004.bin` + 3 polices françaises `NFTR`.
- **Formats à 100 %** : `DMST` (`12 361/12 361`), `MSB` (`477/477`), `BIN` (`69/69`), `DCPB` joueur visibles (`1 202/1 202`), `exec_strings` (`52` traduits, `30` ignorés), `DNGC` (`6 908/6 908`, `696` ignorés).
- **Audit** : **`471 / 471` fichiers complets**, **`0` fichier restant**, **`0` résidu japonais réel** ([docs/AUDIT_BETA02.md](docs/AUDIT_BETA02.md)).
- **Tests automatisés** : `10 / 10 OK` (`tests/test_roundtrip.py`).
- **Test en émulateur** : **validé** sur le dialogue d'ouverture (`iwa_min.NFTR`). Reste à valider `op_logo`, `op_txt`, `system.NFTR`, `btl88.NFTR`, clavier `overlay_0004.bin` et partie complète.
- **Patch `xdelta3`** : `patches/saga2_fr_beta03.xdelta` (`304 122` B, vérifié bit-à-bit).

## Arborescence

```text
/tools          Chaîne d'outils Python reproductible
/extracted      Extractions de référence (JSON stables JA/EN)
/translations   Fichiers de traduction de travail (JSON stables)
/glossary       Table d'encodage française (fr_charmap.json) & glossaire
/fonts          Polices NFTR françaises étendues + aperçus PNG
/tests          Suite de tests automatisés (round-trip, codec, NFTR)
/docs           Documentation complémentaire
/reports        Rapports JSON (NitroFS, diff JP/EN, progression, build)
/patches        Emplacement prévu des patchs xdelta3
```

## Utilisation rapide

```powershell
# 1. Extraire les systèmes de fichiers JP & EN et comparer
python tools/extract_nitrofs.py
python tools/analyze_diff.py

# 2. Extraire tous les textes structurés (avec contrôle round-trip bit-à-bit)
python tools/extract_all.py

# 3. Générer les polices NFTR étendues (plage Shift-JIS inutilisée 0x8540..0x856C)
python tools/nftr_tool.py

# 4. Construire la ROM PoC française et valider
python tools/poc_french_test.py

# 5. Lancer les tests automatisés et mettre à jour le rapport
python tests/test_roundtrip.py
python tools/export_progress.py
```

## Documentation

- [ROM_MAPPING.md](ROM_MAPPING.md) — Cartographie complète des ROMs, overlays, fichiers NitroFS et diff JP/EN.
- [TECHNICAL_DOCUMENTATION.md](TECHNICAL_DOCUMENTATION.md) — Spécifications binaires vérifiées (`DMST`, `MSB`, `DNGC`, `DCPB`, `BIN`, `NFTR`) et encodage `0x85xx`.
- [TRANSLATION_PROGRESS.md](TRANSLATION_PROGRESS.md) — Progression détaillée (distinction textes connus vs couverture réelle).
- [GLOSSARY.md](GLOSSARY.md) — Glossaire terminologique initial.
- [KNOWN_ISSUES.md](KNOWN_ISSUES.md) — Limitations actuelles et points bloquants.
- [ROADMAP.md](ROADMAP.md) — Feuille de route jusqu'à la v1.0.
- [CHANGELOG.md](CHANGELOG.md) — Historique des jalons.
