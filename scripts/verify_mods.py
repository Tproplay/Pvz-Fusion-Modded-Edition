"""
Verification script for PvZ Fusion v4.2 Modded Edition builds.
Scans the game directories to verify all mod author folders, required framework DLLs,
core BepInEx interop/harmony patches, configurations, and duplicate basenames.
"""

import sys
from collections import Counter
from pathlib import Path


EXPECTED_MOD_DIRS = [
    "Mods - Wuxuan 4.2",
    "Mods - Libra 4.2",
    "Mods - Salmon 4.2",
    "Mods - Murong 4.2",
    "Mods - 4.2 Loose",
    "Mods - Inf75 4.2",
    "Mods - Magnetar 4.2",
    "Mods - Aurora 4.2",
    "salmon",
    "XUnity.AutoTranslator",
    "XUnity.ResourceRedirector",
]

CORE_FRAMEWORK_PLUGINS = [
    "CustomizeLib.BepInEx.dll",
    "MengxiLib.BepInEx.dll",
    "FusionPerfFix.dll",
]

REQUIRED_CORE_DLLS = [
    "Il2CppInterop.Common.dll",
    "Il2CppInterop.Runtime.dll",
    "Il2CppInterop.HarmonySupport.dll",
    "Newtonsoft.Json.dll",
    "XUnity.Common.dll",
]


def verify_build(build_path_str: str) -> bool:
    build_path = Path(build_path_str)
    print("\n==================================================")
    print(f"Verifying build: {build_path.name}")
    print("==================================================")

    if not build_path.exists():
        print(f"  [ERROR] Directory not found: {build_path}")
        return False

    all_passed = True

    # 1. Check Root Executable
    game_exe = build_path / "PlantsVsZombiesRH.exe"
    if game_exe.exists():
        print("  [OK] Game executable found (PlantsVsZombiesRH.exe)")
    else:
        print("  [ERROR] Missing PlantsVsZombiesRH.exe")
        all_passed = False

    bepinex_dir = build_path / "BepInEx"

    # 2. Check BepInEx/core/ required DLLs
    core_dir = bepinex_dir / "core"
    missing_bep_core = [d for d in REQUIRED_CORE_DLLS if not (core_dir / d).exists()]
    if not missing_bep_core:
        print(f"  [OK] All {len(REQUIRED_CORE_DLLS)} required BepInEx/core/ DLLs present")
    else:
        print(f"  [ERROR] Missing BepInEx/core/ DLLs: {missing_bep_core}")
        all_passed = False

    # 3. Check BepInEx.cfg
    bepinex_cfg = bepinex_dir / "config" / "BepInEx.cfg"
    if bepinex_cfg.exists():
        print("  [OK] BepInEx.cfg found")
    else:
        print("  [ERROR] Missing BepInEx.cfg")
        all_passed = False

    # 4. Check Core Framework Plugins
    plugins_dir = bepinex_dir / "plugins"
    if not plugins_dir.exists():
        print(f"  [ERROR] Missing plugins directory: {plugins_dir}")
        return False

    missing_core = [dll for dll in CORE_FRAMEWORK_PLUGINS if not (plugins_dir / dll).exists()]
    if not missing_core:
        print(f"  [OK] All {len(CORE_FRAMEWORK_PLUGINS)} root framework DLLs present in plugins/")
    else:
        print(f"  [ERROR] Missing root framework DLLs in plugins/: {missing_core}")
        all_passed = False

    # 5. Check Categorized Mod Directories
    print("\n  Categorized Mod Folders:")
    for mod_dir_name in EXPECTED_MOD_DIRS:
        mod_dir = plugins_dir / mod_dir_name
        if mod_dir.exists() and mod_dir.is_dir():
            count = sum(1 for _ in mod_dir.rglob("*.dll"))
            print(f"    - {mod_dir_name:<30}: {count:>3} DLLs")
        else:
            print(f"    - {mod_dir_name:<30}: [MISSING]")
            all_passed = False

    # 6. Total & Duplicate Basename Check
    all_dlls = list(plugins_dir.rglob("*.dll"))
    name_counts = Counter(p.name.lower() for p in all_dlls)
    dups = {k: v for k, v in name_counts.items() if v > 1}
    print(f"\n  [INFO] Total active plugin DLLs: {len(all_dlls)}")
    if dups:
        print(f"  [ERROR] Duplicate DLL basenames found: {dups}")
        all_passed = False
    else:
        print("  [OK] 0 duplicate DLL basenames")

    # 7. Check pre-warmed interop cache
    interop_dir = bepinex_dir / "interop"
    if interop_dir.exists() and any(interop_dir.glob("*.dll")):
        print(f"  [OK] Interop cache pre-warmed ({len(list(interop_dir.glob('*.dll')))} DLLs)")
    else:
        print("  [WARNING] BepInEx/interop/ is empty (first boot will take 10-15 min)")

    if all_passed:
        print("\n  >>> BUILD VERIFICATION SUCCESSFUL <<<")
    else:
        print("\n  >>> BUILD VERIFICATION HAD ERRORS <<<")

    return all_passed


def main():
    root = Path(__file__).resolve().parent.parent
    targets = [
        root / "Build" / "PvZ_Fusion_4.2_Modded_Full",
        root / "Build" / "PvZ_Fusion_4.2_Modded_Full_Test",
    ]
    if len(sys.argv) > 1:
        targets = [Path(arg) for arg in sys.argv[1:]]

    found_any = False
    success = True
    for t in targets:
        if t.exists():
            found_any = True
            if not verify_build(str(t)):
                success = False
        else:
            print(f"Build not found at: {t}")

    sys.exit(0 if (found_any and success) else 1)


if __name__ == "__main__":
    main()
