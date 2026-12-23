# Mods dropped since the 26.3 pack

## Removed

- AppleSkin 3.0.10 crashes the 26.4 client on startup. It is omitted from both
  sides until a compatible build is available.
- **Straw Statues**: no statues are placed on Gurt. They appear only in recipe-book
  data.
- **Puzzles Lib**: needed only by Straw Statues.
- **Silk**: needed only by BlueMap Marker Manager 2.1.x. BMM 2.2.0 for 26.4 doesn't
  use it.
- **CICADA**: no mod in the pack depends on it.
- **Armor Hider** was dropped in the move to 26.4.1, which it doesn't support. The
  pack only installed it on the server, so players never had its settings screen,
  and Gurt's `world/armor-hider.json` had no player settings.
- **Eunomia**: needed only by Armor Hider.

## Server mods omitted

- **AudioPlayer Roleplay** ran from an unreleased local build during the world
  audit. The saved custom goat horns use base AudioPlayer, which remains in the pack.
- **Disconnect Packet Fix** was in the 26.3 manifest but absent from the live
  server and the 26.4 world audit.

## Client mods awaiting 26.4 builds

- Bundles Beyond
- Item Model Browser
- Voxy
