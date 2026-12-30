# Vanilla Ish — 26.4.1

The pack used by Gurt. The 26.4 and 26.3 packs are preserved in Git history.

Install it in a Minecraft 26.4.1 instance. A 26.4 client can't join Gurt after
the 26.4.1 upgrade.

- Minecraft 26.4.1, Fabric Loader 0.20.1, Fabric API 0.170.1+26.4.1.
- The pack includes 68 mods. AppleSkin 3.0.10 for 26.4 runs on both sides.
  Item Model Browser 1.5.2 runs on the client.
- Durability Tooltip 1.3.0.1 requires Papyrus Config Library, which replaces
  SuperMartijn642's Config Library. The pack includes Papyrus 1.1.0.
- 14 of the 64 Modrinth mods are alpha, beta or release candidate builds
  (Armor Poser, AudioPlayer, Camera Utils, Chat Signing Hider,
  Datapack Injector, Enhanced Groups, Inhabitor, ItemSwapper, Mod Menu,
  Peek, Server Resource Pack Checker, Simple Voice Chat, Status, View Distance Fix).
- Etched 5.1.0-fabric.0-alpha.10 and Experimental Player Carts 0.1.6 come from
  their GitHub releases.
- The pack pins two Gurt forks from GitHub.
  [Immersive Paintings](https://github.com/Logan9312/ImmersivePaintings/releases/tag/v0.8.3-gurt26.4)
  runs on both sides and [Head Index](https://github.com/Logan9312/HeadIndex/releases/tag/v1.2.2-gurt26.4)
  runs on the server.
- BlueMap Entities 1.6 and FabricExporter 1.0.22 use the same JARs as Gurt
  on 26.3. Both load on 26.4.1.
- See [SKIPPED_MODS.md](SKIPPED_MODS.md) for the mods dropped from the 26.3 pack.

## Testing

With AppleSkin and Item Model Browser back in the pack, a 26.4.1 client with
all 48 client mods joined a local test server running all 46 server mods.

Before the 26.4.1 deployment, a copy of Gurt was started on 26.4.1 with this
pack's 45 server mods and checked against the copy before the upgrade. Every chunk,
entity, block entity, player file, scoreboard score and game rule survived; the only
changed scores were the in-game clock. All 40 datapacks loaded, and the startup
warnings matched the 26.4 run. A 26.4.1 client with the pack's 45 client mods
applied every mixin with no new warnings.

Connected Banners 0.5.56 was added afterwards. The same client check passes with it, and
Gurt needs no change because the mod is client-only.

Immersive Paintings 0.8.3 was tested on a copy of Gurt's painting chunks. All 13 placed
paintings came through two save cycles unchanged, and a 26.4.1 client with the pack's mods
showed them, uploaded a new one and changed its depth. The server and every client need the
same version.

The earlier 26.4 upgrade was tested the same way. All 13 placed Immersive Paintings
survived it, and a 26.4 client joined a local server with voice chat connected.

## Datapacks

- Vanilla Tweaks datapacks and crafting tweaks are the 26.4 versions from
  [Vanilla Tweaks](https://vanillatweaks.net/), with the same selection as the 26.3 pack.
- Nubz' Ancient Flowers is
  [v1.1.1-gurt26.4](https://github.com/Logan9312/nubz-ancient-flowers/releases/tag/v1.1.1-gurt26.4)
  from the `minecraft-26.4` branch of the fork. It has the same behaviour as Gurt's 26.3
  build, in the JSON format that 26.4 requires.
- **Color Splash** (datapack and resource pack) and **ModelApplier** don't have 26.4
  builds on Modrinth yet. Their entries still point at the 26.3 files, which load on 26.4.1.
- **Universal Dying** is still the 1.26–1.26.2 zip. It loads on 26.4.1.
- 26.4.1 uses the same data and resource pack formats as 26.4 (129 and 104).
