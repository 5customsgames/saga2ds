# Cartographie ROM — SaGa 2 DS (`CSGJ`)

## 1. Empreintes des archives et ROMs fournies

| Version | Fichier | Taille (octets) | SHA-256 |
|---|---|---:|---|
| Archive JP | `SaGa 2 - Hihou Densetsu - Goddess of Destiny (Japan).zip` | 65 697 105 | `82A573C9D66A02B0374ACFA789263D654D6DF4064BCD911D2315D05F6296C7F0` |
| **ROM JP** | `SaGa 2 - Hihou Densetsu - Goddess of Destiny (Japan).nds` | 134 217 728 | `A896E7596B0B5CC4EB3740DD566D32B75C0FF943129F55B67885DD95B9F703C3` |
| Archive EN | `SaGa 2 - Legend of the Relics - Goddess of Destiny (Japan) (T-En by Crimson Nocturnal v2.12) (n).zip` | 65 870 445 | `A7233BE60111B826A3920E358FDA01950CEA03AB8C726E49A9D2423D40F4F923` |
| **ROM EN** | `SaGa 2 - Legend of the Relics - Goddess of Destiny (Japan) [T-En by Crimson Nocturnal v2.12] [n].nds` | 125 207 004 | `92529AF23D6F7DAE35C4343F7AF8F6CBE83069D94FCB73DB859AAB985E32C7B8` |

## 2. En-tête Nintendo DS (JP)

- **Titre interne** : `SAGA2`
- **Game Code** : `CSGJ`
- **Maker Code** : `GD`
- **Version ROM** : `0`
- **Taille utilisée (header `0x80`)** : `126 870 056` octets
- **CRC Secure Area** : `0x9F17` (JP) / `0xDA7C` (EN)
- **CRC Header** : `0x01A1` (JP) / `0xBE50` (EN)
- **ARM9** : RAM `0x02000000`, Entry `0x02000800`, Taille `1 209 592` B (JP) / `1 209 548` B (EN), **non compressé**
  - SHA-256 JP : `F5BACC84BD5375E2128920EF566BC4C4AC755CB238F2364BB96093C57897A19E`
  - SHA-256 EN : `18FD87BA7B1594C5112027AC4DEBC18961B62E4DB04248FD3AFC990EF030BFE4`
- **ARM7** : RAM `0x02380000`, Entry `0x02380000`, Taille `168 484` B (**identique JP/EN**)
  - SHA-256 : `E85D95D1718FF1E04EC91D53B19EE89E975CE357D50E2B00A6FB38D72BD45938`
- **Icon / Banner** : `2 112` B (modifié en EN et en PoC FR)

## 3. Overlays ARM9 (5 overlays, ARM7 = 0)

| ID | File ID | Adresse RAM | Taille (B) | Compressé | Modifié en EN ? | Rôle observé |
|---:|---:|---|---:|---|---|---|
| 0 | 0 | `0x0213C9C0` | 224 512 | Non | Non | Non investigué |
| **1** | 1 | `0x0213C9C0` | 231 712 | Non | **Oui** (174 B, 14 zones) | Messages de fin de combat (`0x037FE4..0x038108`) |
| 2 | 2 | `0x0213C9C0` | 171 584 | Non | Non | Non investigué |
| 3 | 3 | `0x0213C9C0` | 20 704 | Non | Non | Non investigué |
| **4** | 4 | `0x0213C9C0` | 148 736 | Non | **Oui** (2 055 B, 2 zones) | Grille/clavier saisie du nom (`0x0202E0..0x0206A1`) + table pointeurs (`0x02175C`) |

## 4. Système de fichiers NitroFS

- **Entrées FAT totales** : `6 176` (`6 171` fichiers nommés + `5` overlays ARM9 + **`0` fichier non référencé**)
- **Comparaison JP vs EN** :
  - `5 659` fichiers identiques
  - `509` fichiers modifiés
  - `3` fichiers uniquement JP vs `3` uniquement EN (`data/menu/logo/logo_racjin.{NCGR,NCLR,NSCR}` renommés en minuscules en EN)

### Répartition des fichiers modifiés en EN (509)

| Répertoire | Fichiers | Format | Statut FR |
|---|---:|---|---|
| `data/msg/` | 44 (`38 .mst`, `6 .msb`) | `DMST`, `MSB` | **Extrait & round-trip OK** |
| `data/chara/` | 5 (`4 DNGC`, `1 BIN`) | `DNGC`, `BIN\x00` | **Extrait & round-trip OK** |
| `data/event/` | 12 | `DNGC` | **Extrait & round-trip OK** |
| `data/field/` | 3 | `DNGC` | **Extrait & round-trip OK** |
| `data/item/` | 4 | `DNGC` | **Extrait & round-trip OK** |
| `data/script/` (racine) | 3 | `DNGC` | **Extrait & round-trip OK** |
| `data/script/{field,player,scene,symbol,treasure}/` | 397 (sur 578 `.scripb`) | `DCPB` | **Extrait & round-trip OK** |
| `data/sound/` | 1 (`sound_musicbox.bin`) | `BIN\x00` | **Extrait & round-trip OK** |
| `data/font/` | 3 (`iwa_min`, `system`, `btl88`) | `NFTR` (`RTFN`) | **Outillé + 45 glyphes FR ajoutés** |
| `data/0_title/` | 7 | `NCGR/NCLR/NSCR` | À localiser |
| `data/bgd/` | 3 | `NCGR/NSCR` | À localiser |
| `data/menu/bg1/` | 22 | `NCGR/NCLR/NSCR` | À localiser |
| `data/menu/bg2/` | 2 | `NCGR/NSCR` | À localiser |
| `data/menu/logo/` | 3 (+ `logo_racjin.*`) | `NCGR/NCLR/NSCR` | À localiser |

## 5. Candidats non indexés / à auditer

- `data/event/team_name_table.bin` (`BIN\x00`, identique JP/EN, 14 chaînes JP détectées — ex. `の一致`, `千載一遇`, `幼馴染`) : **Zone à investiguer**
- `test/menu/gaya/msg_gaya_female.bin` (52 chaînes JP) : **Dossier test (probablement inutilisé, à confirmer)**
- `test/menu/gaya/msg_gaya_male.bin` (53 chaînes JP) : **Dossier test (probablement inutilisé, à confirmer)**

## 6. ROM de preuve de concept (Alpha 04)

- **Sortie** : `work/build/saga2_fr_alpha04_poc.nds` (non commitée)
- **Taille** : `126 875 848` octets
- **SHA-256** : `ECBBF55902C9D3B0118B33D4C01935394398011BD756DDBF4A2CA084C66E935F`
- **Fichiers modifiés** : 9 (`3 NFTR` + `6 fichiers texte`) — `37` chaînes françaises réinsérées, réouverture vérifiée (`reopen_verified: true`).
