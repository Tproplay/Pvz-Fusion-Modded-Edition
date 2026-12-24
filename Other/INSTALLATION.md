# PvZ Fusion v4.2 Modded Edition - Installation Steps

**Content vs. Vanilla v4.2:** **1,340 plants** *(+580 over vanilla's 760)* | **291 zombies** *(+48 over vanilla's 243)* | **550 active plugin DLLs**

> **Archive Password (all Google Drive `.7z` files):** **`Tproplay`**  
> All Google Drive archives are header-encrypted `.7z` files (extract with 7-Zip) to prevent Google Drive automated false-positive flags.

## Downloads
- **Google Drive `v4.2` Folder:** https://drive.google.com/drive/folders/1dHwVbkulaSdz0pGVqTo8-CfVOau9v7cn
- **Standalone Full Game (`PvZF_ME_v4.2.7z` — 2,410.85 MB):** [Full/](https://drive.google.com/drive/folders/1tLGB_UZOJMgl5TzjMyanMCkCaGK-x6rD) *(password: `Tproplay`)*
- **Mods Only:** [GitHub Releases](https://github.com/Tproplay/Pvz-Fusion-Modded-Edition/releases/tag/v4.2) (`PvZF_ME_v4.2_ModsOnly.zip`, no password) | [Google Drive Full/](https://drive.google.com/drive/folders/1tLGB_UZOJMgl5TzjMyanMCkCaGK-x6rD) (`PvZF_ME_v4.2_ModsOnly.7z`, password: `Tproplay`)
- **Modular Parted Packs:** [Parted/](https://drive.google.com/drive/folders/1Hc29zdbC2azVFZvmzhCmwFhwv8kUXcvw) *(password: `Tproplay`)*
- **Individual Mods (`plugins/`), Docs & Translations:** [Mods/](https://drive.google.com/drive/folders/16N3LODEI99Yw7LtpZ-oJawJfAKE4fqq2) | [Mods/plugins/](https://drive.google.com/drive/folders/1HX3WEswTVVxTPZo5gJgJbh6alI0WaybZ) *(password: `Tproplay`)*

## Option A: Full Standalone Version (Recommended)
1. Download `PvZF_ME_v4.2.7z` (2,410.85 MB) from Google Drive (`Full/`).
2. Extract it with 7-Zip using password **`Tproplay`** to a clean folder (avoid `Program Files` or OneDrive-synced folders).
3. Run `PlantsVsZombiesRH.exe`.
   - First boot takes a bit longer while BepInEx/Harmony initializes all 550 DLLs.

## Option B: Mods Only (if you already have vanilla PvZ Fusion v4.2)
1. Download `PvZF_ME_v4.2_ModsOnly.zip` from GitHub Releases (no password) or `PvZF_ME_v4.2_ModsOnly.7z` (1,957.23 MB) from Google Drive (`Full/`, password **`Tproplay`**).
2. Extract directly into your vanilla PvZ Fusion v4.2 game directory (overwrite when prompted so `winhttp.dll`, `doorstop_config.ini`, `dotnet/`, and `BepInEx/` land beside `PlantsVsZombiesRH.exe`).
3. Optional: Copy `Translation/` from Drive `Mods/` into `BepInEx/Translation/` for the merged AutoTranslator English dictionary.
4. Run `PlantsVsZombiesRH.exe`.

## Option C: Modular Parted Packs (pick what you want)
1. **Required first:** Extract `Part00_Core_PvZF_ME_v4.2.7z` into your vanilla PvZ Fusion v4.2 game directory (password **`Tproplay`**).
2. Extract any mod packs you want into the same game directory (password **`Tproplay`**):
   - `Part01_Wuxuan_PvZF_ME_v4.2_Part1of5.7z` through `Part01_Wuxuan_PvZF_ME_v4.2_Part5of5.7z` (extract **all 5** for the full Wuxuan pack)
   - `Part02_Libra_PvZF_ME_v4.2.7z`
   - `Part03_Salmon_PvZF_ME_v4.2.7z`
   - `Part04_Murong_PvZF_ME_v4.2.7z`
   - `Part05_Inf75_PvZF_ME_v4.2.7z`
   - `Part06_Loose_PvZF_ME_v4.2.7z`
   - `Part07_Magnetar_PvZF_ME_v4.2.7z`
   - `Part08_Aurora_PvZF_ME_v4.2.7z`
3. Optional: Copy `Translation/` from Drive `Mods/` into `BepInEx/Translation/`.
4. Run `PlantsVsZombiesRH.exe`.

## In-Game Controls
- **Magnetar Client**: Press `Right Shift` to open the mod menu.

## SHA-256 Checksums
- `PvZF_ME_v4.2.7z`: `a47231e42550d0c3d080ef1614dc0a58bcb6e6b836361434c8ac4155ca8c112b`
- `PvZF_ME_v4.2_ModsOnly.7z`: `f7e282b13dc6ecc940e5b519f6694405b9575fed909ca5dfcf27c7997114e9c0`
- `PvZF_ME_v4.2_ModsOnly.zip` *(GitHub Releases)*: `ef6a96bc3865c637e3d525b81f93a1280eebfbf78c78ecf103d055857038fdd6`

Full per-part checksums are attached in [`SHA256SUMS.txt`](https://github.com/Tproplay/Pvz-Fusion-Modded-Edition/releases/download/v4.2/SHA256SUMS.txt).
