# Progression de la traduction — SaGa 2 FR

Dernière mise à jour : `2026-12-21T21:05:57` — Version : **Alpha 04 (PoC)**

## Synthèse

| Indicateur | Valeur |
|---|---|
| Textes structurés identifiés (slots) | 25606 |
| Textes structurés non vides (JA) | 24910 |
| Textes extraits (JSON stables) | 25606 |
| Textes traduits (PoC) | 19204 |
| Textes réinsérés dans la ROM PoC | 37 |
| Textes validés en jeu (émulateur) | 0 |
| Candidats non indexés à auditer | 3 |
| Bugs connus / bloquants | 0 |
| **% traduction (textes structurés connus)** | **77.09 %** |
| **% validation en jeu** | **0.0 %** |

> [!IMPORTANT]
> Le pourcentage ci-dessus porte **exclusivement sur les 24 910 textes structurés extraits** (`DMST`, `MSB`, `DNGC`, `DCPB`, `BIN`).
> Il ne représente **pas** la couverture réelle totale du jeu, qui inclut également :
> - Chaînes intégrées dans `arm9.bin` (32 régions diff JP/EN)
> - Chaînes intégrées dans `overlay_0001.bin` (combats) et `overlay_0004.bin` (clavier de saisie du nom)
> - 37 fichiers graphiques modifiés (`data/0_title`, `data/bgd`, `data/menu/bg1`, `data/menu/bg2`, `data/menu/logo`)
> - 3 fichiers candidats à auditer (`data/event/team_name_table.bin`, `test/menu/gaya/msg_gaya_female.bin`, `test/menu/gaya/msg_gaya_male.bin`)

## Détail par format

| Format | Slots totaux | Entrées JA non vides | Traduites | Validées en jeu | Problèmes |
|---|---:|---:|---:|---:|---:|
| `dmst` | 12361 | 12361 | 10548 | 0 | 0 |
| `msb` | 477 | 477 | 477 | 0 | 0 |
| `dngc` | 7604 | 6908 | 6908 | 0 | 0 |
| `dcpb` | 5095 | 5095 | 1202 | 0 | 0 |
| `bin_tables` | 69 | 69 | 69 | 0 | 0 |
