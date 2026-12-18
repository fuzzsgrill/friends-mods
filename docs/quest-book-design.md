# Mods for Friends quest book design

Date: 2026-12-11
Pack: Mods for Friends (NeoForge 1.21.1), repo `fuzzsgrill/friends-mods`
Modelled on the Tech Theatre Mods book (`fuzzsgrill/tech-theatremods`, `docs/superpowers/specs/2026-11-24-quest-book-design.md`).

## Intent

An optional quest book for a group of friends. Each chapter starts **guided** (what the mod
is for, for players who haven't used it) and climbs to a **real build** at the end. Ignoring
the book costs nothing, and progress made in free play counts when a player opens it later.

## Structure

| Group | Contents | Phase |
|---|---|---|
| Start Here | Welcome (how the book, parties, homes, JEI, minimap, sound muffler and waystones work); Getting Started (first-hour mods) | 1 |
| Departments | One chapter per area: Create, Mekanism, Power (Powah, Mekanism Generators), Storage (Refined Storage + Infinity Booster, backpacks), Engineering (PneumaticCraft), Building (Macaw's, Create: Interiors), Nature & Exploration (Dynamic Trees, Naturalist, Duckling, Oh The Biomes We've Gone, YUNG's caves) | 2 |
| Challenges | "Friendly Rivalry": standalone group goals (warm-ups, big builds, legends), open from day one in any order, cosmetic rewards | 3 |

## Rules

- No locks across chapters, and none inside the challenge track. Start Here has no locks.
  Inside a department a quest may depend on an earlier one only where it's genuinely needed.
- Detect, don't consume: item tasks never take items.
- Checkmarks only where nothing can be detected, and never on a capstone.
- Each department has one or two capstones (`shape="gear"`).
- Rewards are small and never skip a quest's own progression.

## FTB Quests 2101.x file format (verified 2026-12-11)

Established by booting the book on a NeoForge 21.1.268 test server and comparing what
FTB Quests 2101.1.41 re-saves (`tools/quests/roundtrip.py`, 0 differences):

- IDs must be positive signed 64-bit values; FTB silently replaces IDs whose first hex digit
  is 8-F, which breaks dependencies and saved progress. `stable_id` clears the top bit.
- Titles and descriptions live in `lang/en_us.snbt` (`chapter.<ID>.title`,
  `chapter_group.<ID>.title`, `quest.<ID>.title`, `quest.<ID>.quest_desc`), not in the chapter files.
- Icons are `{ id: "..." }`; task and reward items are `{ count: 1, id: "..." }`, with the
  task's required amount in the task's own `count` (omitted when 1). Plain-string icons are
  dropped silently.
- Observation tasks use `observation_type: "block" | "block_tag"` (plus the older `observe_type`).
- Biome tasks store just `biome: "<namespace>:<id>"` (a leading `#` would mean a biome tag). `check.py` validates biome IDs against `data/*/worldgen/biome/` in the jars.

## Update for the newer mods (2026-12-15, approved)

**Why:** the mods added since 1.6 had no quests. **Approach:** extend the book. Rejected: one "New Mods" chapter (mixes
beginner and late-game quests) and a rewrite (three teams already have progress, which is stored by quest ID).

- Existing quest slugs and tasks are never changed or removed; only text may be corrected.
- New chapters: Mystical Agriculture (with XyCraft's Extractor) and Just Dire Things.
- Added to existing chapters: `/back`, shaders and pausing farms (Welcome); crook, hammer, sluice, cobblestone generator,
  bonsai (Getting Started); drawers (Storage); bears (Nature); three group goals (Friendly Rivalry).
- New task type: look at a creature (`observe_entity`). FTB Quests can't detect taming one particular animal.

Facts checked on a test server, since the mods don't explain them: adult grizzlies can't be tamed or bred; wild ones
have a 30% chance of a cub, which tames with raw beef and keeps its owner when it grows up. Goo takes 2 minutes at tier 1
and sleeps after each use.

## Update for 1.14.0's mods, pack 1.15.0 (2026-12-16)

New chapter: Hostile Neural Networks. Added elsewhere: crafting table on a stick and Mega Torch (Getting Started),
elevator (Building), portable grid (Storage), Data Center (Friendly Rivalry). Existing quests are unchanged.

## Update for Chipped, Botany Pots and Immersive Engineering, pack 1.17.0 (2026-12-17)

New chapter: Immersive Engineering. Added elsewhere: hopper botany pot (Getting Started), essence in pots (Mystical
Agriculture), three Chipped quests (Building). Existing quests are unchanged.

## Update for pack 1.18.x, pack 1.19.0 (2026-12-18)

New chapter: Kitchen (Farmer's Delight, Cooking for Blockheads, Refined Delight). Added elsewhere: Flux Networks (Power),
External Storage, Iron Chests and Sophisticated Storage (Storage). Existing quests are unchanged.

Pack 1.19.2: four Modular Routers quests added to Storage.

Pack 1.20.1: new Ender IO (10 quests) and Oritech (9 quests) chapters.
