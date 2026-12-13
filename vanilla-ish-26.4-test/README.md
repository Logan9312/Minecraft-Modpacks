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
- Straw Statues and Puzzles Lib are removed, along with other mods that don't have
  26.4 builds yet. See [SKIPPED_MODS.md](SKIPPED_MODS.md).

## Testing so far

- All 62 JARs downloaded and checked against their hashes.
- Every declared dependency and `breaks` range is satisfied.
- The `check-packs` workflow boots a dedicated server with the 43 server-side mods
  and all 28 datapacks on a fresh flat world. It reaches "Done" and stops cleanly.
  Not yet tested on a real client or with a copy of the Gurt world.

## Datapacks

- Vanilla Tweaks datapacks and crafting tweaks are the 26.4 versions from
  [Vanilla Tweaks](https://vanillatweaks.net/), with the same selection as the 26.3 pack.
- Nubz' Ancient Flowers is
  [v1.1.1-gurt26.4](https://github.com/Logan9312/nubz-ancient-flowers/releases/tag/v1.1.1-gurt26.4)
  from the `minecraft-26.4` branch of the fork. It has the same behaviour as Gurt's 26.3
  build, in the JSON format that 26.4 requires.

## Blockers before Gurt can move to 26.4

- **Immersive Paintings has no 26.4 build.** Gurt's world contains placed
  paintings. Starting the world without the mod would delete them.
- **Color Splash** (datapack and resource pack) and **ModelApplier** don't have 26.4
  builds on Modrinth yet. Their entries still point at the 26.3 files. They load on
  26.4 but haven't been played with.
- **Universal Dying** is still the 1.26–1.26.2 zip. It loads on 26.4 but hasn't been
  played with.
- Minecraft 26.4.1-rc-1 is out. Expect to re-pin for the hotfix.
