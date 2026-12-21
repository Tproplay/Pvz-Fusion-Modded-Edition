using System.Diagnostics;
using System.Reflection;
using BepInEx;
using BepInEx.Logging;
using BepInEx.Unity.IL2CPP;
using CustomizeLib.BepInEx;
using HarmonyLib;
using System.Text.RegularExpressions;

namespace FusionPerfFix;

[BepInPlugin("com.tproplay.fusionperffix", "FusionPerfFix", "1.0.0")]
public class Plugin : BasePlugin
{
    private static ManualLogSource _log;
    private static Harmony _harmony;
    private static long _lastUltDetectTicks;
    private static long _lastIronLifeTicks;
    private static readonly long _throttleTicks = Stopwatch.Frequency / 4; // 4 Hz (250 ms)
    private static bool _ugmInitAttempted;
    private static bool _ugmAvailable;
    private static MethodInfo _ugmGetComponent;
    private static FieldInfo _ugmAllowDeath;
    private static FieldInfo _ugmAllowEscape;

    public override void Load()
    {
        _log = Log;
        _harmony = new Harmony("com.tproplay.fusionperffix");

        // Fix Almanac entries whose title/description fell back to "植物 <id>" or blank.
        var updateText = AccessTools.Method(typeof(AlmanacPlantWindow), "UpdateText", new[] { typeof(PlantType) });
        if (updateText != null)
        {
            _harmony.Patch(updateText, postfix: new HarmonyMethod(typeof(Plugin), nameof(FixMissingAlmanacText)));
            _log.LogInfo("FusionPerfFix patched AlmanacPlantWindow.UpdateText for missing custom plant text fallback.");
        }

        // Guard Zombie.TakeDamage for Ghostly Messenger (ID 5001) so native TakeDamage never runs after Chongqi calls Die(2).
        var takeDamage = AccessTools.Method(typeof(Zombie), "TakeDamage",
            new[] { typeof(int), typeof(IDamageMaker), typeof(DamageType), typeof(PlantType), typeof(bool) });
        if (takeDamage != null)
        {
            var guard = new HarmonyMethod(typeof(Plugin), nameof(GuardGhostlyMessengerTakeDamage))
            {
                priority = Priority.Last
            };
            _harmony.Patch(takeDamage, prefix: guard);
            _log.LogInfo("FusionPerfFix patched Zombie.TakeDamage (Last guard) for Ghostly Messenger (5001).");
        }

        // DarkOliveGatling loads before/after us depending on load order; wait briefly for its assembly & patch.
        Task.Run(async () =>
        {
            for (int attempt = 0; attempt < 20; attempt++)
            {
                if (TryPatchDarkOliveGatling())
                    return;
                await Task.Delay(500);
            }
            _log.LogInfo("DarkOliveGatling not found; nothing to optimize.");
        });
    }

    private static bool TryInitGhostlyMessenger()
    {
        if (_ugmInitAttempted) return _ugmAvailable;
        _ugmInitAttempted = true;
        var ugmType = AccessTools.TypeByName("UltimateGhostlyMessenger.BepInEx.UltimateGhostlyMessenger");
        if (ugmType == null) return false;

        _ugmGetComponent = typeof(UnityEngine.GameObject)
            .GetMethods(BindingFlags.Public | BindingFlags.Instance)
            .FirstOrDefault(m => m.Name == "GetComponent" && m.IsGenericMethodDefinition && m.GetParameters().Length == 0)
            ?.MakeGenericMethod(ugmType);
        _ugmAllowDeath = ugmType.GetField("allowDeath", BindingFlags.Public | BindingFlags.NonPublic | BindingFlags.Instance);
        _ugmAllowEscape = ugmType.GetField("allowEscape", BindingFlags.Public | BindingFlags.NonPublic | BindingFlags.Instance);
        _ugmAvailable = _ugmGetComponent != null;
        return _ugmAvailable;
    }

    private static bool GuardGhostlyMessengerTakeDamage(Zombie __instance, int theDamage, IDamageMaker damageFrom, DamageType theDamageType, PlantType reportType, bool fix)
    {
        if (__instance == null || __instance.Pointer == IntPtr.Zero)
            return false;

        if ((int)__instance.theZombieType != 5001)
            return true;

        try
        {
            if (__instance.beforeDying)
                return false;

            if (!TryInitGhostlyMessenger())
                return true;

            var go = __instance.gameObject;
            if (go == null)
                return false;

            var comp = _ugmGetComponent.Invoke(go, null);
            if (comp == null)
                return false;

            bool allowDeath = _ugmAllowDeath != null && _ugmAllowDeath.GetValue(comp) is true;
            bool allowEscape = _ugmAllowEscape != null && _ugmAllowEscape.GetValue(comp) is true;
            if (allowDeath || allowEscape)
                return false;
        }
        catch
        {
            return false;
        }

        return true;
    }

    private static bool TryPatchDarkOliveGatling()
    {
        var driverType = AccessTools.TypeByName("DarkOliveGatling.BepInEx.SickleFloatDriver");
        var pluginType = AccessTools.TypeByName("DarkOliveGatling.BepInEx.Plugin");
        if (driverType == null || pluginType == null)
            return false;

        int patched = 0;

        var driverPostfix = driverType.GetMethod("Postfix", BindingFlags.Static | BindingFlags.Public | BindingFlags.NonPublic);
        if (driverPostfix != null)
        {
            _harmony.Patch(driverPostfix, prefix: new HarmonyMethod(typeof(Plugin), nameof(GateWhenNoBoard)));
            patched++;
        }

        // DarkOliveGatling calls FindObjectsOfType<Plant>() / <Bucket>() every single frame; throttle to 4 Hz.
        var driveUlt = pluginType.GetMethod("DriveUltDetect", BindingFlags.Static | BindingFlags.Public | BindingFlags.NonPublic);
        if (driveUlt != null)
        {
            _harmony.Patch(driveUlt, prefix: new HarmonyMethod(typeof(Plugin), nameof(ThrottleUltDetect)));
            patched++;
        }

        var driveIron = pluginType.GetMethod("DriveIronLife", BindingFlags.Static | BindingFlags.Public | BindingFlags.NonPublic);
        if (driveIron != null)
        {
            _harmony.Patch(driveIron, prefix: new HarmonyMethod(typeof(Plugin), nameof(ThrottleIronLife)));
            patched++;
        }

        _log.LogInfo($"FusionPerfFix applied {patched} optimization patches to DarkOliveGatling (gate off-board + 4Hz scan throttle).");
        return true;
    }

    private static bool GateWhenNoBoard()
    {
        return Board.Instance != null;
    }

    private static bool ThrottleUltDetect()
    {
        long now = Stopwatch.GetTimestamp();
        if (now - _lastUltDetectTicks < _throttleTicks)
            return false;
        _lastUltDetectTicks = now;
        return true;
    }

    private static readonly Regex TrailingIdRegex = new(@"(\s*\(-?\d+\))+$", RegexOptions.Compiled);
    private static readonly Regex RichTextTagRegex = new(@"<[^>]*>", RegexOptions.Compiled);
    private static readonly HashSet<int> LoggedAlmanacIds = new();

    private static void FixMissingAlmanacText(AlmanacPlantWindow __instance, PlantType thePlantType)
    {
        if (__instance == null) return;
        int id = (int)thePlantType;

        var introTmp = __instance.showedPlantIntroduce;
        string currentIntro = introTmp != null ? (introTmp.text ?? "") : "";
        // Game's fallback for missing entries is empty rich-text tags like "<color=#0E276C></color>\n\n\n\n" (27 chars).
        bool introMissing = string.IsNullOrWhiteSpace(RichTextTagRegex.Replace(currentIntro, ""));

        string currentName = "";
        if (__instance.showedPlantName != null && __instance.showedPlantName.Count > 0 && __instance.showedPlantName[0] != null)
            currentName = __instance.showedPlantName[0].text ?? "";

        bool nameIsFallback = string.IsNullOrWhiteSpace(currentName)
            || currentName.StartsWith("植物 " + id)
            || currentName.StartsWith("Plant " + id)
            || currentName.StartsWith("Plants " + id)
            || TrailingIdRegex.Matches(currentName).Count > 1;

        if (!introMissing && !nameIsFallback)
            return;

        if (!CustomCore.PlantsAlmanac.TryGetValue(thePlantType, out var entry))
        {
            if (LoggedAlmanacIds.Add(id))
            {
                string extra = "";
                try
                {
                    if (__instance.showedPlant != null)
                    {
                        var comps = __instance.showedPlant.GetComponents<UnityEngine.Component>()
                            .Select(c => c?.GetIl2CppType()?.FullName ?? "?")
                            .Distinct();
                        extra = $" prefab='{__instance.showedPlant.name}' comps=[{string.Join(", ", comps)}]";
                    }
                }
                catch { }
                _log.LogWarning($"[AlmanacFix] No CustomCore.PlantsAlmanac entry for PlantType {id} (name='{currentName}').{extra}");
            }
            return;
        }

        if (nameIsFallback && !string.IsNullOrWhiteSpace(entry.name) && __instance.showedPlantName != null)
        {
            string cleanName = TrailingIdRegex.Replace(entry.name.Trim(), "").Trim();
            string formattedName = $"{cleanName}({id})";
            for (int i = 0; i < __instance.showedPlantName.Count; i++)
            {
                if (__instance.showedPlantName[i] != null)
                    __instance.showedPlantName[i].text = formattedName;
            }
        }

        bool wroteIntro = false;
        if (introMissing && introTmp != null)
        {
            string text = entry.info ?? "";
            if (!string.IsNullOrWhiteSpace(entry.introduce))
                text = string.IsNullOrWhiteSpace(text) ? entry.introduce : $"{text}\n\n{entry.introduce}";
            if (!string.IsNullOrWhiteSpace(text))
            {
                introTmp.gameObject.SetActive(true);
                introTmp.enabled = true;
                var c = introTmp.color;
                if (c.a < 0.99f) introTmp.color = new UnityEngine.Color(c.r, c.g, c.b, 1f);
                introTmp.text = text;
                introTmp.ForceMeshUpdate(true, true);
                if (__instance.plantTextContent != null)
                    UnityEngine.UI.LayoutRebuilder.ForceRebuildLayoutImmediate(__instance.plantTextContent);
                if (__instance.plantTextScrollbar != null)
                    __instance.plantTextScrollbar.value = 1f;
                wroteIntro = true;
            }
        }

        if (LoggedAlmanacIds.Add(id))
        {
            _log.LogInfo($"[AlmanacFix] id={id} nameFallback={nameIsFallback} introMissing={introMissing} wroteIntro={wroteIntro} " +
                         $"curIntroLen={currentIntro.Length} entryInfoLen={(entry.info?.Length ?? 0)} entryIntroLen={(entry.introduce?.Length ?? 0)} " +
                         $"tmpNull={introTmp == null} tmpActive={(introTmp != null && introTmp.gameObject.activeInHierarchy)}");
        }
    }

    private static bool ThrottleIronLife()
    {
        long now = Stopwatch.GetTimestamp();
        if (now - _lastIronLifeTicks < _throttleTicks)
            return false;
        _lastIronLifeTicks = now;
        return true;
    }
}
