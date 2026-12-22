"""Generate and verify an xdelta3 patch from the clean JP ROM to a built FR ROM."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(r"C:\Users\UniKennY\.gemini\antigravity\scratch\saga2-fr")
DEFAULT_JP = ROOT / "work/roms/saga2_jp.nds"
DEFAULT_TARGET = ROOT / "work/build/saga2_fr_alpha04_poc.nds"
DEFAULT_PATCH = ROOT / "patches/saga2_fr_alpha04_poc.xdelta"
FALLBACK_XDELTA = Path(r"D:\Cartmod\tengai\xdelta.exe")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(1024 * 1024):
            h.update(chunk)
    return h.hexdigest().upper()


def find_xdelta(explicit: str | None = None) -> str:
    if explicit and Path(explicit).exists():
        return str(Path(explicit))
    env_bin = os.environ.get("XDELTA_BIN")
    if env_bin and Path(env_bin).exists():
        return env_bin
    for name in ("xdelta3", "xdelta"):
        found = shutil.which(name)
        if found:
            return found
    if FALLBACK_XDELTA.exists():
        return str(FALLBACK_XDELTA)
    raise FileNotFoundError("xdelta3/xdelta executable not found.")


def make_and_verify_patch(jp_rom: Path, target_rom: Path, patch_out: Path, xdelta_bin: str) -> dict:
    patch_out.parent.mkdir(parents=True, exist_ok=True)
    if patch_out.exists():
        patch_out.unlink()

    # Create universally compatible patch: no LZMA secondary compression (-S none)
    # and empty app header (-A=) so no local absolute paths are embedded.
    cmd_enc = [
        xdelta_bin,
        "-e",
        "-f",
        "-S",
        "none",
        "-A=",
        "-s",
        str(jp_rom),
        str(target_rom),
        str(patch_out),
    ]
    res_enc = subprocess.run(cmd_enc, capture_output=True, text=True, check=False)
    if res_enc.returncode != 0:
        raise RuntimeError(f"xdelta encode failed ({res_enc.returncode}): {res_enc.stderr or res_enc.stdout}")

    # Verify patch by applying it back to the clean JP ROM
    target_sha = sha256_file(target_rom)
    jp_sha = sha256_file(jp_rom)
    patch_sha = sha256_file(patch_out)

    with tempfile.TemporaryDirectory() as td:
        rebuilt = Path(td) / "verified.nds"
        cmd_dec = [xdelta_bin, "-d", "-f", "-s", str(jp_rom), str(patch_out), str(rebuilt)]
        res_dec = subprocess.run(cmd_dec, capture_output=True, text=True, check=False)
        if res_dec.returncode != 0:
            raise RuntimeError(f"xdelta decode failed ({res_dec.returncode}): {res_dec.stderr or res_dec.stdout}")
        rebuilt_sha = sha256_file(rebuilt)
        verified = rebuilt_sha == target_sha

    if not verified:
        raise AssertionError(f"Patch verification FAILED: {rebuilt_sha} != {target_sha}")

    return {
        "xdelta_bin": xdelta_bin,
        "base_rom": str(jp_rom),
        "base_sha256": jp_sha,
        "target_rom": str(target_rom),
        "target_size": target_rom.stat().st_size,
        "target_sha256": target_sha,
        "patch_file": str(patch_out),
        "patch_size": patch_out.stat().st_size,
        "patch_sha256": patch_sha,
        "verify_apply_sha256": rebuilt_sha,
        "verified_exact": verified,
    }


def main():
    ap = argparse.ArgumentParser(description="Create and verify an xdelta3 patch for SaGa 2 FR.")
    ap.add_argument("--base", type=Path, default=DEFAULT_JP)
    ap.add_argument("--target", type=Path, default=DEFAULT_TARGET)
    ap.add_argument("--out", type=Path, default=DEFAULT_PATCH)
    ap.add_argument("--xdelta", type=str, default=None)
    args = ap.parse_args()

    xdelta_bin = find_xdelta(args.xdelta)
    rep = make_and_verify_patch(args.base, args.target, args.out, xdelta_bin)
    rep_path = ROOT / "reports" / f"patch_{args.out.stem}.json"
    rep_path.write_text(json.dumps(rep, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(rep, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
