"""
Release Packaging Script for Plants vs. Zombies Fusion Modded Edition.
Creates distribution ZIP archives using standard Python libraries.

Supports packaging:
  1. Full Game Standalone (PvZF_ME_<version>.zip)
  2. Mods & Framework Addon (PvZF_ME_<version>_ModsOnly.zip)
  3. Modular Multi-Part Packs (Part00 through Part09, with optional Wuxuan split)
"""

import argparse
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_PACKED_DIR = ROOT_DIR / "Build" / "PvZ_Fusion_4.2_Modded_Full"
DEFAULT_DIST_DIR = ROOT_DIR / "dist"
DEFAULT_VERSION = "v4.2"
EXCLUDED_TOP_LEVEL_DIRS = {"exported_parts"}
DEFAULT_ENCRYPT_PREFIXES = ("Part03_Salmon", "Part06_Loose")


def compute_sha256(filepath: Path) -> str:
    sha = hashlib.sha256()
    with open(filepath, "rb") as f:
        while chunk := f.read(1024 * 1024):
            sha.update(chunk)
    return sha.hexdigest()


def record_checksum(checksum_path: Path | None, archive_path: Path, digest: str):
    if checksum_path is None:
        return
    checksum_path.parent.mkdir(parents=True, exist_ok=True)
    with open(checksum_path, "a", encoding="utf-8") as f:
        f.write(f"{digest}  {archive_path.name}\n")


def zip_directory_contents(
    source_dir: Path,
    zip_file: zipfile.ZipFile,
    base_arc: str = "",
    exclude_top_dirs: set[str] | None = None,
):
    for root, dirs, files in os.walk(source_dir):
        root_path = Path(root)
        if exclude_top_dirs and root_path == source_dir:
            dirs[:] = [d for d in dirs if d not in exclude_top_dirs]
        for f in files:
            if f.endswith(".log"):
                continue
            full_path = root_path / f
            rel_path = full_path.relative_to(source_dir)
            arc_name = str(Path(base_arc) / rel_path).replace("\\", "/")
            zip_file.write(full_path, arc_name)


def write_7z_from_list(
    out_7z: Path,
    base_dir: Path,
    rel_paths: list[str],
    password: str,
    compress_level: int = 5,
):
    """Create a header-encrypted .7z archive from paths relative to base_dir without copying files."""
    seven_z = shutil.which("7z") or shutil.which("7zz") or shutil.which("7za")
    if not seven_z:
        raise RuntimeError("7z binary not found on PATH; install p7zip-full / 7-Zip to create encrypted archives.")

    if out_7z.exists():
        out_7z.unlink()

    with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".txt", delete=False) as tf:
        for p in rel_paths:
            tf.write(f"{p}\n")
        list_path = Path(tf.name)

    try:
        cmd = [
            seven_z,
            "a",
            "-t7z",
            "-mhe=on",
            f"-p{password}",
            f"-mx={compress_level}",
            "-xr!*.log",
            str(out_7z.resolve()),
            f"@{list_path.resolve()}",
        ]
        result = subprocess.run(cmd, cwd=base_dir, capture_output=True, text=True)
        if result.returncode != 0:
            raise RuntimeError(f"7z failed ({result.returncode}): {result.stderr or result.stdout}")
    finally:
        list_path.unlink(missing_ok=True)


def should_encrypt_archive(
    archive_name: str,
    encrypt_password: str | None,
    encrypt_prefixes: tuple[str, ...],
) -> bool:
    if not encrypt_password:
        return False
    if not encrypt_prefixes or any(p in ("all", "*") for p in encrypt_prefixes):
        return True
    return archive_name.startswith(encrypt_prefixes)


def pack_full(
    packed_dir: Path,
    dist_dir: Path,
    version: str,
    checksum_path: Path | None,
    encrypt_password: str | None = None,
    encrypt_prefixes: tuple[str, ...] = ("all",),
):
    print("\n[1/3] Packaging Standalone Full Game...")
    dist_dir.mkdir(parents=True, exist_ok=True)
    base_name = f"PvZF_ME_{version}"
    enc = should_encrypt_archive(base_name, encrypt_password, encrypt_prefixes)
    out_path = dist_dir / f"{base_name}.{'7z' if enc else 'zip'}"
    if out_path.exists():
        out_path.unlink()

    if enc:
        rel_paths = [
            entry.name
            for entry in sorted(packed_dir.iterdir(), key=lambda p: p.name.lower())
            if entry.name not in EXCLUDED_TOP_LEVEL_DIRS
        ]
        write_7z_from_list(out_path, packed_dir, rel_paths, encrypt_password)
    else:
        with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
            zip_directory_contents(packed_dir, zf, exclude_top_dirs=EXCLUDED_TOP_LEVEL_DIRS)

    size_mb = out_path.stat().st_size / (1024 * 1024)
    digest = compute_sha256(out_path)
    record_checksum(checksum_path, out_path, digest)
    suffix = " (encrypted .7z)" if enc else ""
    print(f"  [OK] Created {out_path.name} ({size_mb:.2f} MB){suffix}")
    print(f"  SHA-256: {digest}")


def pack_mods_only(
    packed_dir: Path,
    dist_dir: Path,
    version: str,
    checksum_path: Path | None,
    encrypt_password: str | None = None,
    encrypt_prefixes: tuple[str, ...] = ("all",),
):
    print("\n[2/3] Packaging Mods and Framework Addon...")
    dist_dir.mkdir(parents=True, exist_ok=True)
    base_name = f"PvZF_ME_{version}_ModsOnly"
    enc = should_encrypt_archive(base_name, encrypt_password, encrypt_prefixes)
    out_path = dist_dir / f"{base_name}.{'7z' if enc else 'zip'}"
    if out_path.exists():
        out_path.unlink()

    if enc:
        rel_paths = []
        for root_file in ["winhttp.dll", "doorstop_config.ini", ".doorstop_version"]:
            if (packed_dir / root_file).exists():
                rel_paths.append(root_file)
        if (packed_dir / "dotnet").exists():
            rel_paths.append("dotnet")
        for sub in ["config", "patchers", "core", "plugins", "Translation"]:
            if (packed_dir / "BepInEx" / sub).exists():
                rel_paths.append(f"BepInEx/{sub}")
        write_7z_from_list(out_path, packed_dir, rel_paths, encrypt_password)
    else:
        with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
            for root_file in ["winhttp.dll", "doorstop_config.ini", ".doorstop_version"]:
                rf = packed_dir / root_file
                if rf.exists():
                    zf.write(rf, root_file)

            dotnet_dir = packed_dir / "dotnet"
            if dotnet_dir.exists():
                zip_directory_contents(dotnet_dir, zf, "dotnet")

            bepinex_src = packed_dir / "BepInEx"
            for sub in ["config", "patchers", "core", "plugins", "Translation"]:
                sub_path = bepinex_src / sub
                if sub_path.exists():
                    zip_directory_contents(sub_path, zf, f"BepInEx/{sub}")

    size_mb = out_path.stat().st_size / (1024 * 1024)
    digest = compute_sha256(out_path)
    record_checksum(checksum_path, out_path, digest)
    suffix = " (encrypted .7z)" if enc else ""
    print(f"  [OK] Created {out_path.name} ({size_mb:.2f} MB){suffix}")
    print(f"  SHA-256: {digest}")


def pack_wuxuan_split(
    packed_dir: Path,
    wuxuan_dir: Path,
    modular_dir: Path,
    version: str,
    parts: int,
    checksum_path: Path | None,
    encrypt_password: str | None = None,
    encrypt_prefixes: tuple[str, ...] = ("all",),
):
    if not wuxuan_dir.exists():
        print(f"  [SKIP] {wuxuan_dir.name} not found")
        return

    all_files = sorted(
        (p for p in wuxuan_dir.rglob("*") if p.is_file() and not p.name.endswith(".log")),
        key=lambda p: str(p.relative_to(wuxuan_dir)).lower(),
    )
    if not all_files:
        print(f"  [SKIP] {wuxuan_dir.name} is empty")
        return

    base_name = f"Part01_Wuxuan_PvZF_ME_{version}"
    enc = should_encrypt_archive(base_name, encrypt_password, encrypt_prefixes)

    if parts <= 1:
        out_p = modular_dir / f"{base_name}.{'7z' if enc else 'zip'}"
        if enc:
            rel_paths = [fp.relative_to(packed_dir).as_posix() for fp in all_files]
            write_7z_from_list(out_p, packed_dir, rel_paths, encrypt_password)
        else:
            with zipfile.ZipFile(out_p, "w", zipfile.ZIP_DEFLATED) as zf:
                for fp in all_files:
                    rel = fp.relative_to(wuxuan_dir)
                    zf.write(fp, f"BepInEx/plugins/{wuxuan_dir.name}/{rel.as_posix()}")
        record_checksum(checksum_path, out_p, compute_sha256(out_p))
        print(f"  [OK] Created {out_p.name}{' (encrypted .7z)' if enc else ''}")
        return

    # Greedy size-balanced split across `parts` buckets.
    buckets: list[list[Path]] = [[] for _ in range(parts)]
    bucket_sizes = [0] * parts
    for fp in sorted(all_files, key=lambda p: p.stat().st_size, reverse=True):
        idx = min(range(parts), key=lambda i: bucket_sizes[i])
        buckets[idx].append(fp)
        bucket_sizes[idx] += fp.stat().st_size

    for i, bucket in enumerate(buckets, start=1):
        part_base = f"{base_name}_Part{i}of{parts}"
        out_p = modular_dir / f"{part_base}.{'7z' if enc else 'zip'}"
        sorted_bucket = sorted(bucket, key=lambda p: str(p.relative_to(wuxuan_dir)).lower())
        if enc:
            rel_paths = [fp.relative_to(packed_dir).as_posix() for fp in sorted_bucket]
            write_7z_from_list(out_p, packed_dir, rel_paths, encrypt_password)
        else:
            with zipfile.ZipFile(out_p, "w", zipfile.ZIP_DEFLATED) as zf:
                for fp in sorted_bucket:
                    rel = fp.relative_to(wuxuan_dir)
                    zf.write(fp, f"BepInEx/plugins/{wuxuan_dir.name}/{rel.as_posix()}")
        record_checksum(checksum_path, out_p, compute_sha256(out_p))
        suffix = " (encrypted .7z)" if enc else ""
        print(f"  [OK] Created {out_p.name} ({bucket_sizes[i - 1] / (1024 * 1024):.2f} MB uncompressed){suffix}")


def pack_modular(
    packed_dir: Path,
    dist_dir: Path,
    version: str,
    wuxuan_parts: int,
    checksum_path: Path | None,
    encrypt_password: str | None = None,
    encrypt_prefixes: tuple[str, ...] = ("all",),
):
    print("\n[3/3] Packaging Modular Multi-Part Packs...")
    modular_dir = dist_dir / "modular"
    modular_dir.mkdir(parents=True, exist_ok=True)

    plugins_dir = packed_dir / "BepInEx" / "plugins"
    bepinex_dir = packed_dir / "BepInEx"

    p00_base = f"Part00_Core_PvZF_ME_{version}"
    p00_enc = should_encrypt_archive(p00_base, encrypt_password, encrypt_prefixes)
    p00_out = modular_dir / f"{p00_base}.{'7z' if p00_enc else 'zip'}"
    if p00_enc:
        rel_paths = []
        for root_file in ["winhttp.dll", "doorstop_config.ini", ".doorstop_version"]:
            if (packed_dir / root_file).exists():
                rel_paths.append(root_file)
        for sub in ["core", "patchers", "config", "Translation"]:
            if (bepinex_dir / sub).exists():
                rel_paths.append(f"BepInEx/{sub}")
        for f in sorted(plugins_dir.glob("*.dll"), key=lambda p: p.name.lower()):
            rel_paths.append(f"BepInEx/plugins/{f.name}")
        for folder in ["XUnity.AutoTranslator", "XUnity.ResourceRedirector", "Magnetar Data", "CustomSounds"]:
            if (plugins_dir / folder).exists():
                rel_paths.append(f"BepInEx/plugins/{folder}")
        write_7z_from_list(p00_out, packed_dir, rel_paths, encrypt_password)
    else:
        with zipfile.ZipFile(p00_out, "w", zipfile.ZIP_DEFLATED) as zf:
            for root_file in ["winhttp.dll", "doorstop_config.ini", ".doorstop_version"]:
                rf = packed_dir / root_file
                if rf.exists():
                    zf.write(rf, root_file)
            for sub in ["core", "patchers", "config", "Translation"]:
                p = bepinex_dir / sub
                if p.exists():
                    zip_directory_contents(p, zf, f"BepInEx/{sub}")
            for f in plugins_dir.glob("*.dll"):
                zf.write(f, f"BepInEx/plugins/{f.name}")
            for folder in ["XUnity.AutoTranslator", "XUnity.ResourceRedirector", "Magnetar Data", "CustomSounds"]:
                p = plugins_dir / folder
                if p.exists():
                    zip_directory_contents(p, zf, f"BepInEx/plugins/{folder}")
    record_checksum(checksum_path, p00_out, compute_sha256(p00_out))
    print(f"  [OK] Created {p00_out.name}{' (encrypted .7z)' if p00_enc else ''}")

    pack_wuxuan_split(
        packed_dir,
        plugins_dir / "Mods - Wuxuan 4.2",
        modular_dir,
        version,
        wuxuan_parts,
        checksum_path,
        encrypt_password=encrypt_password,
        encrypt_prefixes=encrypt_prefixes,
    )

    pack_map = {
        f"Part02_Libra_PvZF_ME_{version}.zip": ["Mods - Libra 4.2"],
        f"Part03_Salmon_PvZF_ME_{version}.zip": ["Mods - Salmon 4.2", "salmon"],
        f"Part04_Murong_PvZF_ME_{version}.zip": ["Mods - Murong 4.2"],
        f"Part05_Inf75_PvZF_ME_{version}.zip": ["Mods - Inf75 4.2"],
        f"Part06_Loose_PvZF_ME_{version}.zip": ["Mods - 4.2 Loose"],
        f"Part07_Magnetar_PvZF_ME_{version}.zip": ["Mods - Magnetar 4.2"],
        f"Part08_Aurora_PvZF_ME_{version}.zip": ["Mods - Aurora 4.2"],
        f"Part09_Extras_PvZF_ME_{version}.zip": ["MoreGloves", "MoreShovels", "UltimateProtoBowling"],
    }

    for zip_name, mod_folders in pack_map.items():
        existing_folders = [plugins_dir / mf for mf in mod_folders if (plugins_dir / mf).exists()]
        if not existing_folders:
            print(f"  [SKIP] {zip_name} (no matching folders)")
            continue
        enc = should_encrypt_archive(zip_name, encrypt_password, encrypt_prefixes)
        if enc:
            out_p = modular_dir / Path(zip_name).with_suffix(".7z").name
            rel_paths = [f"BepInEx/plugins/{folder_p.name}" for folder_p in existing_folders]
            write_7z_from_list(out_p, packed_dir, rel_paths, encrypt_password)
            record_checksum(checksum_path, out_p, compute_sha256(out_p))
            print(f"  [OK] Created {out_p.name} (encrypted .7z)")
        else:
            out_p = modular_dir / zip_name
            with zipfile.ZipFile(out_p, "w", zipfile.ZIP_DEFLATED) as zf:
                for folder_p in existing_folders:
                    zip_directory_contents(folder_p, zf, f"BepInEx/plugins/{folder_p.name}")
            record_checksum(checksum_path, out_p, compute_sha256(out_p))
            print(f"  [OK] Created {out_p.name}")


def main():
    parser = argparse.ArgumentParser(description="Package PvZ Fusion Modded Edition releases.")
    parser.add_argument("--full", action="store_true", help="Build standalone full game zip")
    parser.add_argument("--mods", action="store_true", help="Build mods only addon zip")
    parser.add_argument("--modular", action="store_true", help="Build modular multi-part zips")
    parser.add_argument("--all", action="store_true", help="Build all packages")
    parser.add_argument("--version", default=DEFAULT_VERSION, help=f"Version tag (default: {DEFAULT_VERSION})")
    parser.add_argument("--input-dir", type=Path, default=DEFAULT_PACKED_DIR, help="Path to assembled game folder")
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_DIST_DIR, help="Path to output dist folder")
    parser.add_argument("--wuxuan-parts", type=int, default=5, help="Split Wuxuan pack into N parts (default: 5)")
    parser.add_argument("--checksums", type=Path, default=None, help="Append SHA-256 checksums to this file")
    parser.add_argument(
        "--encrypt-password",
        default=None,
        help="Password for header-encrypted .7z archives (e.g. Tproplay)",
    )
    parser.add_argument(
        "--encrypt-parts",
        default="all",
        help="Comma-separated archive prefixes to encrypt, or 'all' (default: all)",
    )
    args = parser.parse_args()

    encrypt_prefixes = tuple(p.strip() for p in args.encrypt_parts.split(",") if p.strip())

    if not any([args.full, args.mods, args.modular, args.all]):
        parser.print_help()
        sys.exit(0)

    if not args.input_dir.exists():
        print(f"[ERROR] Input directory not found: {args.input_dir}", file=sys.stderr)
        sys.exit(1)

    if args.all or args.full:
        pack_full(
            args.input_dir,
            args.output_dir,
            args.version,
            args.checksums,
            encrypt_password=args.encrypt_password,
            encrypt_prefixes=encrypt_prefixes,
        )
    if args.all or args.mods:
        pack_mods_only(
            args.input_dir,
            args.output_dir,
            args.version,
            args.checksums,
            encrypt_password=args.encrypt_password,
            encrypt_prefixes=encrypt_prefixes,
        )
    if args.all or args.modular:
        pack_modular(
            args.input_dir,
            args.output_dir,
            args.version,
            args.wuxuan_parts,
            args.checksums,
            encrypt_password=args.encrypt_password,
            encrypt_prefixes=encrypt_prefixes,
        )

    print("\n[DONE] Packaging complete.")


if __name__ == "__main__":
    main()
