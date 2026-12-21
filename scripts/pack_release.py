"""
Release Packaging Script for Plants vs. Zombies Fusion v4.2 Modded Edition.
Creates distribution ZIP archives using standard Python libraries.

Supports packaging:
  1. Full Game Standalone (PvZF_ME_v4.2.zip)
  2. Mods & Framework Addon (PvZF_ME_v4.2_ModsOnly.zip)
  3. Modular Multi-Part Packs (Part00 through Part09)
"""

import argparse
import hashlib
import os
import sys
import zipfile
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent.parent
PACKED_DIR = ROOT_DIR / "Build" / "PvZ_Fusion_4.2_Modded_Full"
DIST_DIR = ROOT_DIR / "dist"
MODULAR_DIR = DIST_DIR / "modular"
VERSION = "v4.2"


def compute_sha256(filepath: Path) -> str:
    sha = hashlib.sha256()
    with open(filepath, "rb") as f:
        while chunk := f.read(1024 * 1024):
            sha.update(chunk)
    return sha.hexdigest()


def zip_directory_contents(source_dir: Path, zip_file: zipfile.ZipFile, base_arc: str = ""):
    for root, _, files in os.walk(source_dir):
        for f in files:
            full_path = Path(root) / f
            rel_path = full_path.relative_to(source_dir)
            arc_name = str(Path(base_arc) / rel_path).replace("\\", "/")
            zip_file.write(full_path, arc_name)


def pack_full():
    print("\n[1/3] Packaging Standalone Full Game...")
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    out_zip = DIST_DIR / f"PvZF_ME_{VERSION}.zip"
    if out_zip.exists():
        out_zip.unlink()

    with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        zip_directory_contents(PACKED_DIR, zf)

    size_mb = out_zip.stat().st_size / (1024 * 1024)
    print(f"  [OK] Created {out_zip.name} ({size_mb:.2f} MB)")
    print(f"  SHA-256: {compute_sha256(out_zip)}")


def pack_mods_only():
    print("\n[2/3] Packaging Mods and Framework Addon...")
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    out_zip = DIST_DIR / f"PvZF_ME_{VERSION}_ModsOnly.zip"
    if out_zip.exists():
        out_zip.unlink()

    with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        for root_file in ["winhttp.dll", "doorstop_config.ini", ".doorstop_version"]:
            rf = PACKED_DIR / root_file
            if rf.exists():
                zf.write(rf, root_file)

        dotnet_dir = PACKED_DIR / "dotnet"
        if dotnet_dir.exists():
            zip_directory_contents(dotnet_dir, zf, "dotnet")

        bepinex_src = PACKED_DIR / "BepInEx"
        for sub in ["config", "patchers", "core", "plugins"]:
            sub_path = bepinex_src / sub
            if sub_path.exists():
                zip_directory_contents(sub_path, zf, f"BepInEx/{sub}")

    size_mb = out_zip.stat().st_size / (1024 * 1024)
    print(f"  [OK] Created {out_zip.name} ({size_mb:.2f} MB)")
    print(f"  SHA-256: {compute_sha256(out_zip)}")


def pack_modular():
    print("\n[3/3] Packaging Modular Multi-Part Packs...")
    MODULAR_DIR.mkdir(parents=True, exist_ok=True)

    plugins_dir = PACKED_DIR / "BepInEx" / "plugins"
    bepinex_dir = PACKED_DIR / "BepInEx"

    p00_zip = MODULAR_DIR / f"Part00_Core_PvZF_ME_{VERSION}.zip"
    with zipfile.ZipFile(p00_zip, "w", zipfile.ZIP_DEFLATED) as zf:
        for root_file in ["winhttp.dll", "doorstop_config.ini", ".doorstop_version"]:
            rf = PACKED_DIR / root_file
            if rf.exists():
                zf.write(rf, root_file)
        for sub in ["core", "patchers", "config"]:
            p = bepinex_dir / sub
            if p.exists():
                zip_directory_contents(p, zf, f"BepInEx/{sub}")
        for f in plugins_dir.glob("*.dll"):
            zf.write(f, f"BepInEx/plugins/{f.name}")
        for folder in ["XUnity.AutoTranslator", "XUnity.ResourceRedirector", "Magnetar Data", "CustomSounds"]:
            p = plugins_dir / folder
            if p.exists():
                zip_directory_contents(p, zf, f"BepInEx/plugins/{folder}")
    print(f"  [OK] Created {p00_zip.name}")

    pack_map = {
        f"Part01_Wuxuan_PvZF_ME_{VERSION}.zip": ["Mods - Wuxuan 4.2"],
        f"Part02_Libra_PvZF_ME_{VERSION}.zip": ["Mods - Libra 4.2"],
        f"Part03_Salmon_PvZF_ME_{VERSION}.zip": ["Mods - Salmon 4.2", "salmon"],
        f"Part04_Murong_PvZF_ME_{VERSION}.zip": ["Mods - Murong 4.2"],
        f"Part05_Inf75_PvZF_ME_{VERSION}.zip": ["Mods - Inf75 4.2"],
        f"Part06_Loose_PvZF_ME_{VERSION}.zip": ["Mods - 4.2 Loose"],
        f"Part07_Magnetar_PvZF_ME_{VERSION}.zip": ["Mods - Magnetar 4.2"],
        f"Part08_Aurora_PvZF_ME_{VERSION}.zip": ["Mods - Aurora 4.2"],
        f"Part09_Extras_PvZF_ME_{VERSION}.zip": ["MoreGloves", "MoreShovels", "UltimateProtoBowling"],
    }

    for zip_name, mod_folders in pack_map.items():
        out_p = MODULAR_DIR / zip_name
        with zipfile.ZipFile(out_p, "w", zipfile.ZIP_DEFLATED) as zf:
            for mf in mod_folders:
                folder_p = plugins_dir / mf
                if folder_p.exists():
                    zip_directory_contents(folder_p, zf, f"BepInEx/plugins/{mf}")
        print(f"  [OK] Created {out_p.name}")


def main():
    parser = argparse.ArgumentParser(description="Package PvZ Fusion v4.2 Modded Edition releases.")
    parser.add_argument("--full", action="store_true", help="Build standalone full game zip")
    parser.add_argument("--mods", action="store_true", help="Build mods only addon zip")
    parser.add_argument("--modular", action="store_true", help="Build modular multi-part zips")
    parser.add_argument("--all", action="store_true", help="Build all packages")
    args = parser.parse_args()

    if not any([args.full, args.mods, args.modular, args.all]):
        parser.print_help()
        sys.exit(0)

    if args.all or args.full:
        pack_full()
    if args.all or args.mods:
        pack_mods_only()
    if args.all or args.modular:
        pack_modular()

    print("\n[DONE] Packaging complete.")


if __name__ == "__main__":
    main()
