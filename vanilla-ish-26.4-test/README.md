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
- A dedicated server with the 43 server-side mods boots on a fresh flat world
  (152 mods including nested), reaches "Done", and stops cleanly. Not yet tested
  on a real client or with a copy of the Gurt world.

## Blockers before Gurt can move to 26.4

- **Immersive Paintings has no 26.4 build.** Gurt's world contains placed
  paintings. Starting the world without the mod would delete them.
- **Datapacks are still the 26.3 files.** All 26 bundled zips declare a maximum
  data-pack format of 121 or lower. 26.4 uses 129. Each needs a 26.4 release
  (Vanilla Tweaks, Nubz' Ancient Flowers, Universal Dying) or testing.
- **Color Splash** (datapack and resource pack) and **ModelApplier** don't have 26.4
  builds on Modrinth yet. Their entries still point at the 26.3 files.
- Minecraft 26.4.1-rc-1 is out. Expect to re-pin for the hotfix.
