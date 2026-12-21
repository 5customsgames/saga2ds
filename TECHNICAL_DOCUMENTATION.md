# Documentation technique — SaGa 2 DS

Toutes les structures ci-dessous ont été **vérifiées empiriquement** sur la ROM japonaise (`CSGJ`) avec reconstruction **bit-à-bit identique** (`round-trip == exact`).

## 1. Formats textuels vérifiés

### 1.1 `DNGC` (26 fichiers — 7 604 slots, 6 908 non vides)

Fichiers : `data/chara/*_help.bin`, `data/event/*.bin`, `data/field/*_help*.bin`, `data/item/{chain_help,item_chain_word,item_help,legend_name}.bin`, `data/script/{moirai_chain_help,moirai_help,unique_help}.bin`.

```text
0x00: char[4]  magic = "DNGC"
0x04: uint32   count
0x08: uint32   offsets[count]      // offsets absolus depuis le début du fichier
```

Chaque entrée `offsets[i]..offsets[i+1]` contient des chaînes préfixées par longueur (2 chaînes dans la majorité des fichiers) :

```text
uint16 byte_len                    // longueur en octets, octet 0x00 final inclus
byte   data[byte_len]              // Shift-JIS / ASCII terminé par 0x00
byte   pad[byte_len % 2]           // alignement sur 2 octets (0x00)
```

**Aucune limite de longueur fixe** : les offsets sont intégralement recalculés lors de la reconstruction.

### 1.2 `DMST` (38 fichiers — 3 695 blocs, 12 361 chaînes)

Fichiers : `data/msg/*.mst`.

```text
0x00: char[4]  magic = "DMST"
0x04: uint32   block_count
0x08: uint32   block_offsets[block_count]  // offsets absolus
```

Chaque bloc `block_offsets[i]..block_offsets[i+1]` contient :

```text
+0x00: uint32  sub_count
+0x04: struct { uint32 rel_off; uint32 byte_len; } table[sub_count]
       // rel_off est relatif à (block_start + 4)
       // les chaînes n'ont PAS de terminateur NUL
```

### 1.3 `MSB` (6 fichiers — 477 chaînes)

Fichiers : `data/msg/*.msb` (`btl_static_msg`, `camp_static_msg`, `chara_race_name`, `chara_type_name`, `fld_static_msg`, `warning_static_msg`).

Structure strictement identique à un bloc `DMST` unique (`uint32 count`, puis `count` paires `(rel_off depuis 0x04, byte_len)`).

### 1.4 `DCPB` (578 fichiers `.scripb` — 503 avec chaînes, 5 095 chaînes)

Fichiers : `data/script/**/*.scripb` et `test/script/*.scripb`.

```text
0x00: char[4]  magic = "DCPB"
0x04: uint32   bytecode_size
0x08: byte     bytecode[bytecode_size]       // 0 octet modifié entre JP et EN
0x08+bytecode_size: pool optionnel au format MSB exact
```

### 1.5 `BIN\x00` à enregistrements fixes (2 fichiers — 69 chaînes)

```text
0x00: char[4]  magic = "BIN\x00"
0x04: uint32   file_size
0x08: uint32   count
0x0C: uint32   record_size
0x10: uint32   header_size (0x14)
0x14: uint32   offsets[count]
```

| Fichier | Entrées | Taille enreg. | Préfixe | Champ texte max (sans `\0`) | Suffixe |
|---|---:|---:|---:|---:|---:|
| `data/sound/sound_musicbox.bin` | 25 | 68 B | 4 B | 63 B | 0 B |
| `data/chara/meatdic_race.bin` | 44 | 32 B | 4 B | 15 B | 12 B (nom modèle) |

## 2. Exécutables et overlays

- **`arm9.bin`** : **non compressé**. Le diff JP/EN (`1 315` octets sur `32` régions contiguës) ne contient **aucune modification d'instruction de rendu** — uniquement des pointeurs 32 bits vers des chaînes statiques (`0x020Fxxxx`..`0x0211xxxx`) et les chaînes elles-mêmes (en Shift-JIS pleine chasse et ASCII).
- **`overlay_0001.bin`** : chaînes de combat intégrées (`0x037FE4..0x038108`).
- **`overlay_0004.bin`** : table de caractères pleine chasse du clavier de nommage (`0x0202E0..0x0206A1`) et table de pointeurs (`0x02175C..0x022577`).

## 3. Polices `NFTR` (`RTFN` v`0x0101`)

| Fichier | Cellule | Profondeur | Glyphes JP | Encodage | Rôle |
|---|---|---|---:|---|---|
| `iwa_min.NFTR` | 14×14 | 4 bpp (98 B/glyphe) | 1 258 | Shift-JIS (`enc=2`) | Dialogues / scénario |
| `system.NFTR` | 9×9 | 1 bpp (11 B/glyphe) | 1 583 | Shift-JIS (`enc=2`) | Menus, UI, objets, races |
| `btl88.NFTR` | 8×8 | 2 bpp (16 B/glyphe) | 324 | Shift-JIS (`enc=2`) | Textes compacts en combat |
| `btl816.NFTR` | 8×12 | 2 bpp | 162 | Shift-JIS (`enc=2`) | Chiffres/symboles combat (inchangé EN) |
| `btl88_2.NFTR` | 8×8 | 4 bpp | 78 | Shift-JIS (`enc=2`) | Chiffres/symboles (inchangé EN) |
| `btl88_3.NFTR` | 6×8 | 4 bpp | 12 | Shift-JIS (`enc=2`) | Symboles (inchangé EN) |
| `debug.NFTR` | 8×9 | 1 bpp | 218 | CP1252 (`enc=3`) | Debug |

Encodage des pixels vérifié (`PLGC`) : flux binaire contigu **MSB-first**.
Header `FNIF` vérifié : `<BBHBBBBIII` (`20` octets de corps + `8` d'en-tête = `28` B).

## 4. Prise en charge des caractères français (`0x8540..0x856C`)

La plage Shift-JIS **`0x8540..0x856C`** est **100 % inutilisée** dans `iwa_min.NFTR`, `system.NFTR` et `btl88.NFTR`.

- **45 caractères ajoutés** sans écraser aucun glyphe existant (`glossary/fr_charmap.json`) :
  - Minuscules : `à â ä æ ç é è ê ë î ï ô ö œ ù û ü ÿ`
  - Majuscules : `À Â Ä Æ Ç É È Ê Ë Î Ï Ô Ö Œ Ù Û Ü Ÿ`
  - Typographie : `« » ’ ‘ – — ° … €`
- Un bloc `PAMC` de type `0` (mapping direct) est inséré avant le bloc `PAMC` terminal (`type=2`, `next=0`).
- Les glyphes de base ASCII proportionnels sont repris de la version anglaise (`tools/nftr_tool.py`) pour un crénage latin propre, et chaque diacritique est composé directement à partir du glyphe de base du jeu.
- Les codes de contrôle (`\n`, `\p`, `%s`, `%d`, `%c`, `%06d`, `<0xXX>`) et les variables dynamiques (`(主人公名)`) sont préservés et contrôlés automatiquement par `tools/rebuild_rom.py`.
