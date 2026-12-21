# Mod Dependencies (PvZ Fusion v4.2 Modded Edition)

If you are installing mods **individually** from `Mods/plugins/`, install the required dependencies below into `BepInEx/plugins/` as well.

## 1. Core / Framework DLLs (Install First)

| File | Required By | Notes |
|---|---|---|
| `MengxiLib.BepInEx.dll` | **304 mods** (+ 15 explicit `BepInDependency`) | Primary plant/zombie registration library (`mengxi.pvz.lib`). Required by almost all Wuxuan, Libra, Murong, and Salmon mods. |
| `CustomizeLib.BepInEx.dll` | **44 mods** | Secondary plant/zombie registration library. Required by Aurora (`PvZFusionPlus.dll`), Inf75, and several loose mods. |
| `FusionPerfFix.dll` | Recommended for all | Fixes `DarkOliveGatling` FPS drop (100 → 600 FPS), missing Almanac names/descriptions, and guards `UltimateGhostlyMessenger` (ID 5001) on `Zombie.TakeDamage`. |
| `Mods - 4.2 Loose/YueDongCore.BepInEx.dll` | **5 mods** (`com.yuedong.core`) | Shared core library for YueDong-series mods. |
| `Mods - 4.2 Loose/PVZRH.StrongUltimate.dll` | **3 mods** (`com.pvzrh.strongultimate.registry`) | Shared registry for StrongUltimate-series mods. |

## 2. Specific Inter-Mod Dependencies

| Mod | Requires |
|---|---|
| `Mods - 4.2 Loose/UltimateGhostlyMessenger.dll` | `Mods - 4.2 Loose/UltimateDoomMelon.dll` (`inf75.ultimatedoommelon`) |
| `Mods - Magnetar 4.2/Magnetar Client.dll` | `Mods - Magnetar 4.2/DiscordRPC.dll`, `Newtonsoft.Json.dll`, and the entire **`Magnetar Data/`** folder inside `BepInEx/plugins/` |
| `Mods - Magnetar 4.2/SimpleSpawner-4.2.1-Bepinex.dll` | `Mods - Magnetar 4.2/Magnetar Client.dll` |
| `Magnetar Data/Addons/AudioAddon.dll` | `Mods - Magnetar 4.2/Magnetar Client.dll`, `Mods - Magnetar 4.2/SherkeyXD.BepInEx-Sounds-Loader.dll` |
| `Mods - Magnetar 4.2/DiscordRPC.dll` | `Newtonsoft.Json.dll` |

## 3. Optional Components

- **AutoTranslator (English translations):** Keep both `XUnity.AutoTranslator/` and `XUnity.ResourceRedirector/` inside `BepInEx/plugins/`, and copy `Other/Translation/` into `BepInEx/Translation/`.
- **Prerequisite BepInEx Runtime:** Individual plugin DLLs require the v4.2 BepInEx core (`Part00_Prerequisites_And_Core.zip` in `Parted/`, which includes `Il2CppInterop-v1.5.3-pr299` and the patched `Il2CppInterop.HarmonySupport.dll`).

## 4. Known Incompatible / Quarantined Mods (Do Not Add)

- `RogueShootingUltimateJalapeno.BepInEx.dll` — raw `INativeDetour` collides with Harmony on `Zombie.TakeDamage` (causes fatal `AccessViolationException` on any zombie hit).
- `SpecialEffectsExperiment.dll` — severe framerate drop (~7 FPS).
- `ColorfulWorld.dll` — disco-colored plant shader glitch.
