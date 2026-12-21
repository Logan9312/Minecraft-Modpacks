# Vanilla Ish — 26.4

The pack used by Gurt. It's the same mod set as 26.4 Alpha 2, which Gurt has run
since the 26.4 upgrade. The 26.3 pack is preserved in Git history.

Install it in a fresh Minecraft 26.4 instance. If you installed Alpha 1
manually, remove the old AppleSkin JAR before launching.

- Minecraft 26.4, Fabric Loader 0.20.1, Fabric API 0.170.0+26.4.1 (also supports 26.4).
- 61 Modrinth mods pinned to 26.4 builds, choosing stable over preview. 14 are
  still alpha/beta/RC builds (Armor Poser, AudioPlayer, Camera Utils, Chat Signing
  Hider, Datapack Injector, Enhanced Groups, Inhabitor, ItemSwapper, Mod Menu,
  Peek, Server Resource Pack Checker, Simple Voice Chat, Status, View Distance Fix).
- Etched 5.1.0-fabric.0-alpha.9 and Experimental Player Carts 0.1.6 come from
  their GitHub releases.
- The pack pins two Gurt forks from GitHub.
  [Immersive Paintings](https://github.com/Logan9312/ImmersivePaintings/releases/tag/v0.0.1-gurt26.4)
  runs on both sides and [Head Index](https://github.com/Logan9312/HeadIndex/releases/tag/v1.2.2-gurt26.4)
  runs on the server.
- BlueMap Entities 1.6 and FabricExporter 1.0.22 use the same JARs as Gurt
  on 26.3. Both load on 26.4.
- See [SKIPPED_MODS.md](SKIPPED_MODS.md) for the mods dropped from the 26.3 pack.

## Testing

Before deployment, a copy of Gurt was upgraded to 26.4 and checked against the
original. No chunks, entities, player data or scoreboard data were lost. All 13
placed Immersive Paintings survived the upgrade. The 45-mod client joined a local
26.4 server with 47 mods and 28 datapacks, and voice chat connected.

## Datapacks

- Vanilla Tweaks datapacks and crafting tweaks are the 26.4 versions from
  [Vanilla Tweaks](https://vanillatweaks.net/), with the same selection as the 26.3 pack.
- Nubz' Ancient Flowers is
  [v1.1.1-gurt26.4](https://github.com/Logan9312/nubz-ancient-flowers/releases/tag/v1.1.1-gurt26.4)
  from the `minecraft-26.4` branch of the fork. It has the same behaviour as Gurt's 26.3
  build, in the JSON format that 26.4 requires.
- **Color Splash** (datapack and resource pack) and **ModelApplier** don't have 26.4
  builds on Modrinth yet. Their entries still point at the 26.3 files, which load on 26.4.
- **Universal Dying** is still the 1.26–1.26.2 zip. It loads on 26.4.
