# Plants vs. Zombies: Fusion Modded Edition (English Version)

A comprehensive, optimized, and fully organized modded distribution for **Plants vs. Zombies: Fusion v4.2 (English Version)**.

This edition consolidates **550 active plugin DLLs** (community fusion plants, zombies, tools, and AutoTranslator support), structured into dedicated author folders with pre-applied stability patches, FPS optimizations, crash fixes, and merged English translations.

**Community & Support:** [Join our Discord Server](https://discord.gg/mDeAWbfnKP)

---

## Table of Contents
- [Overview](#overview)
- [Key Features](#key-features)
- [Mod Categories and Author Packs](#mod-categories-and-author-packs)
- [Pre-Applied Fixes and Optimizations](#pre-applied-fixes-and-optimizations)
- [Download Options](#download-options)
- [Installation Guide](#installation-guide)
- [In-Game Controls and Usage](#in-game-controls-and-usage)
- [Credits and Author Attributions](#credits-and-author-attributions)
- [Documentation](#documentation)

---

## Overview

Plants vs. Zombies: Fusion is a fan-created reimagining of PvZ that introduces multi-plant hybridization, custom mechanics, and unique boss encounters.

This repository and release suite provide a verified modpack for **v4.2** (`PlantsVsZombiesRH.exe`). All 550 active plugin DLLs have been deduplicated, categorized, tested for runtime crashes and frame drops, and paired with merged `XUnity.AutoTranslator` English translations.

---

## Key Features

- **550 Active Plugin DLLs**: Complete fusion trees spanning custom plants, zombies, bosses, bullets, and levels.
- **Expanded Roster (vs. Vanilla v4.2)**:
  - **Plants**: **1,340** *(+580 over vanilla's 760)*
  - **Zombies**: **291** *(+48 over vanilla's 243)*
- **Built-in Quality of Life Utilities**:
  - **Magnetar Client 4.2.1**: Custom mod menu, utilities, and debug toolset (`Magnetar Data/` pre-configured).
  - **Simple Spawner**: On-demand entity spawner for testing plants and zombies.
- **English Localization**: Pre-configured `XUnity.AutoTranslator` + `XUnity.ResourceRedirector` with merged English dictionary (`Other/Translation/`, 777 unique keys).
- **Performance & Crash Stability**:
  - Upgraded `Il2CppInterop-v1.5.3-pr299` with custom single-hook Dobby dispatch and deferred Harmony batching for faster startup.
  - `FusionPerfFix.dll` resolves `DarkOliveGatling` frame drops (**100 → 600 FPS**), restores missing Almanac names/descriptions, and guards `UltimateGhostlyMessenger` (ID 5001) on `Zombie.TakeDamage`.
  - Quarantined incompatible/broken mods (`RogueShootingUltimateJalapeno.BepInEx.dll`, `SpecialEffectsExperiment.dll`, `ColorfulWorld.dll`).

---

## Mod Categories and Author Packs

All plugins live inside `BepInEx/plugins/` (full list in [Mods/MOD_LIST.md](Mods/MOD_LIST.md)):

| Category Folder | Active DLLs | Description |
| :--- | ---: | :--- |
| **Mods - Wuxuan 4.2** | 260 | Wuxuan Mengxi plant/zombie/level collection (split into 5 zip parts for modular downloads). |
| **Mods - Libra 4.2** | 118 | Libra fusion series plants and zombies. |
| **Mods - Salmon 4.2** | 70 | SalmonCN plant and mechanic creations. |
| **Mods - Murong 4.2** | 28 | Murong Guqing hybrid series. |
| **Mods - 4.2 Loose** | 18 | Standalone v4.2 mods and shared cores (`YueDongCore`, `PVZRH.StrongUltimate`, `UltimateGhostlyMessenger`, etc.). |
| **Mods - Inf75 4.2** | 13 | Inf75 fusion series for v4.2. |
| **salmon** | 9 | Additional SalmonCN / RogueShooting mods (excluding quarantined `RogueShootingUltimateJalapeno.BepInEx.dll`). |
| **Mods - Magnetar 4.2** | 4 | Magnetar Client 4.2.1, Simple Spawner, DiscordRPC, and Sound Loader. |
| **Mods - Aurora 4.2** | 1 | Aurora's `PvZFusionPlus.dll` (ported to BepInEx, English default, update button removed). |
| **XUnity.AutoTranslator & ResourceRedirector** | 25 | AutoTranslator framework and resource redirector. |
| **Root Framework & Fix DLLs** | 3 | `MengxiLib.BepInEx.dll`, `CustomizeLib.BepInEx.dll`, `FusionPerfFix.dll`. |

*(Total: **550 active plugin DLLs**, 0 duplicate basenames — verified via `scripts/verify_mods.py`.)*

---

## Pre-Applied Fixes and Optimizations

1. **Harmony / Dobby Detour Batching (`Il2CppInterop.HarmonySupport.dll`)**:
   - Uses a single Dobby hook per native target address with deferred end-of-chainloader batching, dramatically cutting boot time across 550 DLLs.
2. **`FusionPerfFix.dll` ([source](Mods/FusionPerfFix/))**:
   - Throttles/gates `DarkOliveGatling` background polling (**100 → 600 FPS**).
   - Restores missing Almanac titles/descriptions for custom plants whose text fell back to blank or ID placeholders.
   - Adds a `Priority.Last` safety guard on `Zombie.TakeDamage` for Ghostly Messenger (ID 5001) after `Chongqi` calls `Die(2)`.
3. **Quarantined Incompatible Mods**:
   - `RogueShootingUltimateJalapeno.BepInEx.dll`: installed a raw `INativeDetour` directly on `Zombie.TakeDamage`, colliding with Harmony and causing fatal `AccessViolationException` crashes on any zombie hit.
   - `SpecialEffectsExperiment.dll`: caused severe frame drops (~7 FPS).
   - `ColorfulWorld.dll`: caused flashing disco-colored plant shaders.
4. **Aurora's `PvZFusionPlus.dll` BepInEx Port**:
   - Ported from MelonLoader to BepInEx with English defaults and removed the `"PvZ Fusion+ Updates"` button.
5. **BepInEx Console Logging**:
   - Enabled standard `Fatal, Error, Warning, Message, Info` log levels in `BepInEx.cfg`.

---

## Download Options

- **GitHub Release (`v4.2`)**: [Plants vs. Zombies Fusion Modded Edition v4.2](https://github.com/Tproplay/Pvz-Fusion-Modded-Edition/releases/tag/v4.2) *(contains `PvZF_ME_v4.2_ModsOnly.zip`)*
- **Google Drive `4.2` Folder**: [Google Drive v4.2 Folder](https://drive.google.com/drive/folders/1zlgjSYnnfhd4yaUj1VIq_MZfLca0zTPX)

### Packages

1. **Standalone Full Game (`PvZF_ME_v4.2.zip` — 2,495.83 MB)**
   - Available on: **Google Drive** *(exceeds GitHub's 2 GiB release asset limit)*
   - Folder: [Full/](https://drive.google.com/drive/folders/19x9_wQ7qkZBX2v9vZYoWUQc7BeLe5nH9) | [Direct Download](https://drive.google.com/file/d/1rUb3vzwHwRcL302DPDdjurpHJbn_A5hj/view?usp=sharing)
   - SHA-256: `25f0200adb64fd7039b33254a2ebc4c2fe795ee77cbd9921188ad53acb75f7b2`

2. **Mods Only Addon (`PvZF_ME_v4.2_ModsOnly.zip` — 1,977.73 MB)**
   - Available on: **GitHub Releases** and **Google Drive**
   - Direct Download: [Google Drive](https://drive.google.com/file/d/1jWq5zu7rH7c0I9V69uYpc29VDaQHSJ8b/view?usp=sharing)
   - SHA-256: `ef6a96bc3865c637e3d525b81f93a1280eebfbf78c78ecf103d055857038fdd6`

3. **Modular Multi-Part Packs (Google Drive only)**
   - Folder: [Parted/](https://drive.google.com/drive/folders/1RbqAkoMAZUvlJ2AXzgFUsKg1foUlMxri)
   - Includes `Part00_Core_PvZF_ME_v4.2.zip`, `Part01_Wuxuan_PvZF_ME_v4.2_Part1of5.zip`–`Part5of5.zip` (~247 MB each), and `Part02`–`Part08` (`Part02_Libra_PvZF_ME_v4.2.zip`–`Part08_Aurora_PvZF_ME_v4.2.zip`).
   - **Archive Password (`.7z` parts only):** `Part03_Salmon` and `Part06_Loose` are password-protected `.7z` archives to avoid Google Drive false-positive flags — extract with 7-Zip using password **`Tproplay`**.

4. **Individual Mods & Dependencies**
   - Browse individual mod DLLs and zipped addons (`MagnetarClient-4.2.1-Bepinex-FULL.zip`, `XUnity.AutoTranslator.zip`) in [Google Drive `Mods/`](https://drive.google.com/drive/folders/1jXnOVpIF1mL7kHcmT7eo8aCcOFgy7xcR).
   - Required dependency reference: [Mods/DEPENDENCIES.md](Mods/DEPENDENCIES.md).

5. **Merged Translations (`Other/`)**
   - GitHub: [Other/Translation/](Other/Translation/)
   - Google Drive: [Other/](https://drive.google.com/drive/folders/1f9yAmiK-SKtK3K1S8pznWA35-zyaS8Bl)

---

## Installation Guide

See full instructions in [Other/INSTALLATION.md](Other/INSTALLATION.md).

### Option A: Standalone Full Game (Recommended)
1. Download `PvZF_ME_v4.2.zip` from Google Drive.
2. Extract to a clean folder (avoid `Program Files` or OneDrive-synced paths).
3. Run `PlantsVsZombiesRH.exe`.

### Option B: Mods Only (for vanilla PvZ Fusion v4.2)
1. Download `PvZF_ME_v4.2_ModsOnly.zip` from GitHub Releases or Google Drive.
2. Extract directly into your vanilla PvZ Fusion v4.2 folder (overwrite when prompted).
3. Optional: Copy `Other/Translation/` into `BepInEx/Translation/` for the merged English dictionary.
4. Run `PlantsVsZombiesRH.exe`.

### Option C: Modular Multi-Part Packs
1. **Required first:** Extract `Part00_Core_PvZF_ME_v4.2.zip` into your vanilla PvZ Fusion v4.2 folder.
2. Extract whichever mod packs you want (`Part01_Wuxuan_PvZF_ME_v4.2_Part1of5.zip`–`Part5of5.zip`, `Part02_Libra_PvZF_ME_v4.2.zip`–`Part08_Aurora_PvZF_ME_v4.2.zip`) into the same folder.
   - Note: `Part03_Salmon` and `Part06_Loose` `.7z` archives use password **`Tproplay`**.
3. Optional: Copy `Other/Translation/` into `BepInEx/Translation/`.
4. Run `PlantsVsZombiesRH.exe`.

### Option D: Individual Mods
1. Install `Part00_Core_PvZF_ME_v4.2.zip` first.
2. Check [Mods/DEPENDENCIES.md](Mods/DEPENDENCIES.md) and install required core libraries (`MengxiLib.BepInEx.dll`, `CustomizeLib.BepInEx.dll`, `FusionPerfFix.dll`, etc.) alongside the mods you pick from Drive `4.2/Mods/plugins/`.
3. For Magnetar Client, extract `MagnetarClient-4.2.1-Bepinex-FULL.zip` into your game folder so `Magnetar Data/` sits in `BepInEx/plugins/`.

---

## In-Game Controls and Usage

- **Magnetar Client**: Press `Right Shift` to open the mod menu.
- **Simple Spawner**: Spawn custom plants and zombies on demand.
- **Console Window**: A BepInEx console window opens on startup with `Fatal/Error/Warning/Message/Info` logging enabled.

---

## Credits and Author Attributions

- **Modpack Maintenance & Fixes**:
  - **Tproplay**: Harmony/Dobby detour batching, `FusionPerfFix.dll` optimizations & crash guards, `Zombie.TakeDamage` root-cause bisect, packaging, verification, and Magnetar Client.
  - **❣✰𝓛𝓾𝓷𝓪✰❣**: Community mod collection.
- **Original Game**: PopCap Games / EA
- **PvZ Fusion Original Creator**: Lan Pao Pao (Bluefly)
- **Mod Authors & Contributors**:
  - Wuxuan Mengxi, Libra, SalmonCN, Murong Guqing, Inf75, Aurora (`PvZFusionPlus`), HengMing, LikeFengzi, Ttpersik, and the PvZ Fusion modding community.
- **Tooling & Frameworks**:
  - BepInEx Team (BepInEx 6 IL2CPP)
  - Il2CppInterop Team
  - HarmonyX / MonoMod
  - XUnity.AutoTranslator Team

---

## Documentation

- [Mods/MOD_LIST.md](Mods/MOD_LIST.md) — Full list of all 550 active plugin DLLs.
- [Mods/DEPENDENCIES.md](Mods/DEPENDENCIES.md) — Required libraries and inter-mod dependencies.
- [Other/INSTALLATION.md](Other/INSTALLATION.md) — Standalone installation guide and SHA-256 checksums.
- [PATCH_NOTES.md](PATCH_NOTES.md) — Detailed technical changes and history.
