"""Shorten overflowing location banner names in data/field/field_help.bin (col 0).

The in-game location banner clips around ~45 characters ("Village natal - Maison natale - Chambre des p").
This script keeps every col 0 location name <= 38 characters with crisp, natural French wording.
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
DNGC_PATH = ROOT / "translations/dngc.json"

MAX_CHARS = 38

REPLACEMENTS: dict[str, str] = {
    "Ville des Géants - Boutique des Géants - Bureau du gérant": "Ville Géants - Boutique - Bureau",
    "Village natal - Maison natale - Chambre des parents": "Village - Maison - Chambre parents",
    "Monde 8 - Environs du Palais du Valhalla (Ouest)": "Monde 8 - Environs Valhalla (O)",
    "Petit monde - Environs de la Ville de la Course": "Petit monde - Environs Course",
    "Monde 8 - Environs du Palais du Valhalla (Est)": "Monde 8 - Environs Valhalla (E)",
    "Monde 6 - Environs de la Mégalopole de Vénus": "Monde 6 - Environs de Vénus",
    "Monde 4 - Environs de la Caverne montagneuse": "Monde 4 - Env. Caverne mont.",
    "Monde 4 - Environs de la Caverne de lumière": "Monde 4 - Env. Caverne lumière",
    "Monde 5 - Environs de la Ville des Gardiens": "Monde 5 - Env. Ville Gardiens",
    "Village natal - Maison natale - Ma chambre": "Village natal - Ma chambre",
    "Ruines des Dieux anciens - Intérieur - 1er": "Ruines Dieux anciens - 1er",
    "Ruines des Dieux anciens - Intérieur - 2e": "Ruines Dieux anciens - 2e",
    "Ruines des Dieux anciens - Intérieur - 3e": "Ruines Dieux anciens - 3e",
    "Monde 3 - Environs de la Ville des Géants": "Monde 3 - Env. Ville Géants",
    "Palais du Valhalla - Aile est - Escalier": "Valhalla - Aile est - Escalier",
    "Petit monde - Environs du Donjon perfide": "Petit monde - Donjon perfide",
    "Monde 3 - Environs des Ruines des Géants": "Monde 3 - Env. Ruines Géants",
    "Monde 2 - Environs de la Ville du Désert": "Monde 2 - Env. Ville Désert",
    "Petit monde - Environs du Repaire ninja": "Petit monde - Repaire ninja",
    "Monde 4 - Environs du Volcan sous-marin": "Monde 4 - Volcan sous-marin",
    "Ruines des Dieux anciens - Arrière-cour": "Ruines Dieux - Arrière-cour",
}


def main() -> None:
    data = json.loads(DNGC_PATH.read_text(encoding="utf-8"))
    fixed = 0
    for e in data["entries"]:
        if e["source_file"] == "data/field/field_help.bin" and e["id"].endswith(":0"):
            fr = e.get("fr", "")
            if fr in REPLACEMENTS:
                new_fr = REPLACEMENTS[fr]
                assert len(new_fr) <= MAX_CHARS, f"Too long ({len(new_fr)}): {new_fr}"
                e["fr"] = new_fr
                fixed += 1

    # Verify zero col 0 entries exceed MAX_CHARS
    remaining = [
        (len(e["fr"]), e["id"], e["fr"])
        for e in data["entries"]
        if e["source_file"] == "data/field/field_help.bin" and e["id"].endswith(":0") and len(e.get("fr", "")) > MAX_CHARS
    ]
    assert not remaining, f"Still over {MAX_CHARS} chars: {remaining}"

    DNGC_PATH.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    max_len = max(
        len(e.get("fr", ""))
        for e in data["entries"]
        if e["source_file"] == "data/field/field_help.bin" and e["id"].endswith(":0")
    )
    print(f"Fixed {fixed} location banner names -> max len now: {max_len} chars (0 > {MAX_CHARS})")


if __name__ == "__main__":
    main()
