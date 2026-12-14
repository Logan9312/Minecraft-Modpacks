# Vanilla Ish — 26.4 Test

Work-in-progress 26.4 copy of the Gurt pack (`vanilla-ish`). **Not deployed and
not published.** Gurt stays on the 26.3 pack until this one is ready.

- Minecraft 26.4, Fabric Loader 0.20.1, Fabric API 0.169.4+26.4.
- 60 Modrinth mods pinned to 26.4 builds, choosing stable over preview. 14 are
  still alpha/beta/RC builds (Armor Poser, AudioPlayer, Camera Utils, Chat Signing
  Hider, Datapack Injector, Enhanced Groups, Inhabitor, ItemSwapper, Mod Menu,
  Peek, Server Resource Pack Checker, Simple Voice Chat, Status, View Distance Fix).
- Etched 5.1.0-fabric.0-alpha.9 and Experimental Player Carts 0.1.5 come from
  their GitHub releases.
- The pack pins two Gurt forks from GitHub.
  [Immersive Paintings](https://github.com/Logan9312/ImmersivePaintings/releases/tag/v0.0.1-gurt26.4)
  runs on both sides and [Head Index](https://github.com/Logan9312/HeadIndex/releases/tag/v1.2.2-gurt26.4)
  runs on the server.
- AppleSkin 3.0.10, BlueMap Entities 1.6 and FabricExporter 1.0.22 use the same
  JARs as Gurt on 26.3. All three loaded on the 26.4 server.
- See [SKIPPED_MODS.md](SKIPPED_MODS.md) for the mods left out of this pack.

## Testing so far

- All 67 mod JARs match their pinned hashes. The dedicated server starts and
  stops cleanly with 48 mods and all 28 datapacks on a fresh flat world.
- The 26.4 world audit used these same 48 server JARs plus a local build of
  AudioPlayer Roleplay. All 13 placed Immersive Paintings survived the upgrade.
- A multiplayer join with the full 26.4 client pack still needs testing.

## Datapacks

- Vanilla Tweaks datapacks and crafting tweaks are the 26.4 versions from
  [Vanilla Tweaks](https://vanillatweaks.net/), with the same selection as the 26.3 pack.
- Nubz' Ancient Flowers is
  [v1.1.1-gurt26.4](https://github.com/Logan9312/nubz-ancient-flowers/releases/tag/v1.1.1-gurt26.4)
  from the `minecraft-26.4` branch of the fork. It has the same behaviour as Gurt's 26.3
  build, in the JSON format that 26.4 requires.

## Gameplay checks before upgrading Gurt

- Check that AppleSkin displays hunger information and that the client renders
  the existing Immersive Paintings on a copy of Gurt.
- **Color Splash** (datapack and resource pack) and **ModelApplier** don't have 26.4
  builds on Modrinth yet. Their entries still point at the 26.3 files. They load on
  26.4 but haven't been played with.
- **Universal Dying** is still the 1.26–1.26.2 zip. It loads on 26.4 but hasn't been
  played with.
- Minecraft 26.4.1-rc-1 is out. Expect to re-pin for the hotfix.
