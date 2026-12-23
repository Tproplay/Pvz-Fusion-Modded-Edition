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
2. **`FusionPerfFix.dll` ([source](Mods/Projects/FusionPerfFix/))**:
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

- **GitHub Release (`v4.2`)**: [Plants vs. Zombies Fusion Modded Edition v4.2](https://github.com/Tproplay/Pvz-Fusion-Modded-Edition/releases/tag/v4.2) *(contains `PvZF_ME_v4.2_ModsOnly.zip`, `FusionPerfFix.dll`, and `SHA256SUMS.txt`)*
- **Google Drive `v4.2` Folder**: [Google Drive v4.2 Folder](https://drive.google.com/drive/folders/1dHwVbkulaSdz0pGVqTo8-CfVOau9v7cn)
- **Archive Password (all Google Drive `.7z` archives):** **`Tproplay`** *(header-encrypted with 7-Zip to prevent Google Drive false-positive flags)*

### Packages

1. **Standalone Full Game (`PvZF_ME_v4.2.7z` — 2,410.85 MB)**
   - Available on: **Google Drive** *(exceeds GitHub's 2 GiB release asset limit)*
   - Folder: [Full/](https://drive.google.com/drive/folders/1tLGB_UZOJMgl5TzjMyanMCkCaGK-x6rD) | Password: **`Tproplay`**
   - SHA-256: `a47231e42550d0c3d080ef1614dc0a58bcb6e6b836361434c8ac4155ca8c112b`

2. **Mods Only Addon (`PvZF_ME_v4.2_ModsOnly.7z` — 1,957.23 MB / `.zip` on GitHub Releases)**
   - Available on: **Google Drive** ([Full/](https://drive.google.com/drive/folders/1tLGB_UZOJMgl5TzjMyanMCkCaGK-x6rD), `.7z`, password: **`Tproplay`**) and **GitHub Releases** (`.zip`, no password)
   - SHA-256 (`.7z`): `f7e282b13dc6ecc940e5b519f6694405b9575fed909ca5dfcf27c7997114e9c0`
   - SHA-256 (`.zip`): `ef6a96bc3865c637e3d525b81f93a1280eebfbf78c78ecf103d055857038fdd6`

3. **Modular Multi-Part Packs (Google Drive only)**
   - Folder: [Parted/](https://drive.google.com/drive/folders/1Hc29zdbC2azVFZvmzhCmwFhwv8kUXcvw)
   - Includes `Part00_Core_PvZF_ME_v4.2.7z`, `Part01_Wuxuan_PvZF_ME_v4.2_Part1of5.7z`–`Part5of5.7z` (~246–248 MB each), and `Part02`–`Part08` (`Part02_Libra_PvZF_ME_v4.2.7z`–`Part08_Aurora_PvZF_ME_v4.2.7z`).
   - **Archive Password:** All `.7z` archives uploaded to Google Drive use password **`Tproplay`** (extract with 7-Zip).

4. **Individual Mods, Documentation & Translations (`Mods/`)**
   - Browse per-author encrypted `.7z` archives (~200 MB max each; Wuxuan split into 7 standalone parts) in [Google Drive `Mods/plugins/`](https://drive.google.com/drive/folders/1HX3WEswTVVxTPZo5gJgJbh6alI0WaybZ).
   - Installation notes and merged English translations live in [Google Drive `Mods/`](https://drive.google.com/drive/folders/16N3LODEI99Yw7LtpZ-oJawJfAKE4fqq2) and on GitHub at [Other/Translation/](Other/Translation/).
   - Required dependency reference: [Mods/DEPENDENCIES.md](Mods/DEPENDENCIES.md).

---

## Installation Guide

See full instructions in [Other/INSTALLATION.md](Other/INSTALLATION.md).

### Option A: Standalone Full Game (Recommended)
1. Download `PvZF_ME_v4.2.7z` from Google Drive (`Full/`).
2. Extract it with 7-Zip using password **`Tproplay`** to a clean folder (avoid `Program Files` or OneDrive-synced paths).
3. Run `PlantsVsZombiesRH.exe`.

### Option B: Mods Only (for vanilla PvZ Fusion v4.2)
1. Download `PvZF_ME_v4.2_ModsOnly.zip` from GitHub Releases (no password) or `PvZF_ME_v4.2_ModsOnly.7z` from Google Drive (`Full/`, password **`Tproplay`**).
2. Extract directly into your vanilla PvZ Fusion v4.2 folder (overwrite when prompted).
3. Optional: Copy `Other/Translation/` into `BepInEx/Translation/` for the merged English dictionary.
4. Run `PlantsVsZombiesRH.exe`.

### Option C: Modular Multi-Part Packs
1. **Required first:** Extract `Part00_Core_PvZF_ME_v4.2.7z` into your vanilla PvZ Fusion v4.2 folder (password **`Tproplay`**).
2. Extract whichever mod packs you want (`Part01_Wuxuan_PvZF_ME_v4.2_Part1of5.7z`–`Part5of5.7z`, `Part02_Libra`–`Part08_Aurora`) into the same folder using password **`Tproplay`**.
3. Optional: Copy `Other/Translation/` into `BepInEx/Translation/`.
4. Run `PlantsVsZombiesRH.exe`.

### Option D: Individual Mods
1. Install `Part00_Core_PvZF_ME_v4.2.7z` first (password **`Tproplay`**).
2. Check [Mods/DEPENDENCIES.md](Mods/DEPENDENCIES.md) and install required core libraries (`MengxiLib.BepInEx.dll`, `CustomizeLib.BepInEx.dll`, `FusionPerfFix.dll`, etc.) alongside the per-author `.7z` archives you pick from Drive `v4.2/Mods/plugins/` (password **`Tproplay`**).
3. For Magnetar Client, extract `Magnetar Data.7z` and `Mods - Magnetar 4.2.7z` into `BepInEx/plugins/`.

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
