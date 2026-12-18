# Mods for Friends

NeoForge 1.21.1 (NeoForge 21.1.268) modpack, managed with [packwiz](https://packwiz.infra.link/).

Pack URL (players and the server both install from this):

```
https://raw.githubusercontent.com/fuzzsgrill/friends-mods/main/pack.toml
```

Server: `friendsminecraft.fuzzsgrill.com:14192` (whitelisted).

## Players

**Step-by-step setup for Mac and Windows (Prism Launcher): [docs/player-guide.md](docs/player-guide.md).**
Send friends that page. It covers installing Prism, importing the pack, memory, joining,
the first-hour controls and troubleshooting.

The easy path is a ready-made Prism instance: **Add Instance → Import** and paste
`https://raw.githubusercontent.com/fuzzsgrill/friends-mods/main/dist/Mods-for-Friends.zip`.
It sets up Minecraft 1.21.1 + NeoForge, 6 GB of memory, `packwiz-installer-bootstrap.jar` and
the pre-launch command. Rebuild it with `python3 tools/make_prism_zip.py` only when the
Minecraft/NeoForge version or the pack URL changes. Mod updates don't need a new zip.
`dist/` is in `.packwizignore`, so packwiz never installs the zip into anyone's game.

## Maintainers

```bash
packwiz modrinth add <slug>     # add a mod (prefer Modrinth)
packwiz update --all            # update every mod
packwiz refresh                 # after editing config/ or any .pw.toml
python3 tools/check_mods.py ~/.cache/friends-mods-jars   # download jars, check dependencies
```

Set `side = "client" | "server" | "both"` in `mods/<slug>.pw.toml`. Overrides that differ
from the Modrinth project pages:

| Mod | Side | Why |
|---|---|---|
| extreme_sound_muffler | client | sound settings are per player; nothing to do on the server |
| oh-the-trees-youll-grow | both | Oh The Biomes We've Gone requires it on both sides |
| yungs-better-caves | both | world generation also runs in single player |

FTB Quests, FTB Library, FTB Teams, Architectury and Just Dire Things come from CurseForge
(`packwiz curseforge`); everything else is Modrinth.

Sodium, Iris and Reese's Sodium Options are **pinned** because they only work in matching versions (Iris
1.8.14-beta.1 and Reese's 2.2.6 both want Sodium 0.8.13). Update all three together: check which Sodium
version the new Iris lists on Modrinth, then pick the Reese's release built for that one.
Shader packs are in `shaderpacks/`.

Pack tweaks:
- `config/gravestone-server.toml`: only the owner (or a server op) can break a grave.
- `kubejs/server_scripts/protect_graves.js`: the gravestone mod only checks the owner when a player breaks a
  grave, so this stops machines from robbing graves (Create drills, Mekanism laser/miner/cardboard box,
  Refined Storage destructor, Just Dire Things breaker/swapper). Needs KubeJS and Rhino. When adding a mod
  with a block-breaking machine, test it on a grave owned by someone else.
- `kubejs/server_scripts/early_game_materials.js`: sluice and crook recipes for FTB Stuff & Things, which ships
  none of its own. Drop chances and mesh bonuses are at the top of the file.
- `kubejs/server_scripts/home_commands.js`: adds `/sethome` and `/home` on top of the Set Home mod's `/trigger` commands.
- `kubejs/server_scripts/back_command.js`: `/back` to your newest remaining grave, using the gravestone mod's death records.
- `kubejs/server_scripts/fix_invisible_pets.js`: workaround for a Minecraft 1.21.1 bug where pets turn invisible after
  teleporting to a far-away owner.
- `kubejs/server_scripts/extractor_recipes.js`: lets XyCraft's Extractor make Prosperity Shards from Prosperity Ore.
- Don't add the "Dynamic Lights" datapack mod back: it used about 20% of the server's tick time. LambDynamicLights
  does the same thing on the player's PC. Sodium Dynamic Lights is not used because it needs Sodium Options API,
  which Reese's Sodium Options lists as incompatible.
- The server runs with `SIMULATION_DISTANCE: "7"` and `SPAWN_PROTECTION: "0"` (set in `docker-compose.yml` on the
  server). Spawn protection stopped non-op players building within 16 blocks of spawn, where a base is.
- Gravestone x Curios API Compat (with BaguetteLib, both server only) puts Curios items, such as a worn backpack, back
  in their slots when a grave is broken. Without it they land in the normal inventory.
- `config/almostunified/unification/materials.json`: Almost Unified (with AU: Immersive Engineering) makes duplicate metals
  from different mods one item. `mod_priorities` decides which mod's version wins; changing the order can break quests
  that ask for a metal. Leave `world_gen_unification` off: it removed XyCraft's stone aluminum ore and kept duplicates.
- Retrogen (server only) adds ores from mods added after the world was made to old chunks as they load (XyCraft, Mystical Agriculture, Immersive Engineering and Oritech ores, listed in `config/retrogen.json`)
  (`config/retrogen.json`). It is limited to the listed XyCraft, Mystical Agriculture and Immersive Engineering ore
  features; with no list it would add every mod's ores again. Chunks with over 60 minutes of player time (bases) are
  skipped. Tested on a copy of the world: only natural stone, deepslate, andesite, granite, diorite and tuff changed.
- `config/twerkcropgrowth-common.toml`: the mod picks random blocks around you before checking for plants, so its
  defaults took ~200 crouches for one wheat plant. Raised to about 35.
- `config/naturalist-server.toml`: Naturalist's bears are off; bears come from Bear Necessities and RideablePolarBears.
- `mods/friends-naturalist-balance.jar`: built by `tools/make_naturalist_balance.py`; lowers the damage
  and health of Naturalist's aggressive animals. Change the numbers there, re-run it, then `packwiz refresh`.

Commit and push to `main`; players get it on their next launch, and the server on its
next restart. GitHub caches the files for about 5 minutes, and keeps a separate cache for compressed
requests, which is the one packwiz-installer reads. Before restarting the server, wait until this shows the
new version, or the server will say "already up to date" and keep the old pack:

```bash
curl -s --compressed https://raw.githubusercontent.com/fuzzsgrill/friends-mods/main/pack.toml | grep ^version
```

## Quest book

The quest book is FTB Quests (open it from the inventory button or the quest book item).
Parties share progress: `/ftbteams party create <name>`, then `/ftbteams party invite <player>`.

Quests are generated, not edited by hand. The source is `tools/quests/chapters/*.py`
(design: `docs/quest-book-design.md`):

```bash
python3 tools/check_mods.py <jar dir>                # downloads the pack's jars into <jar dir>
python3 tools/quests/check.py <jar dir>              # item IDs + no-lock rules
python3 -m unittest tools/quests/test_quests.py
python3 tools/quests/build.py                        # writes config/ftbquests/quests
packwiz refresh
```

To prove FTB Quests reads the book exactly as built, boot a test server with the pack and
compare: `python3 tools/quests/roundtrip.py config/ftbquests/quests <server>/config/ftbquests/quests`
should report 0 differences.

Quests edited in-game on the server are overwritten by packwiz on the next restart
unless the change is copied back into `tools/quests/chapters/`.

## Server backups

`tools/server/backup.sh` is installed on the server as `~/backup.sh`. Cron runs it every hour; it does nothing if
nobody has played since the last backup. Backups of `world` and `config` go to `~/backups/auto/`: the newest 12, plus
the last one of each day for 14 days. The log is `~/backups/auto/backup.log`. Run `~/backup.sh force` for one right now.

To restore, on the server:

```
cd ~ && docker compose stop
mv data/world data/world.old
tar -xzf backups/auto/auto-DATE.tgz -C data world
docker compose up -d
```

Delete `data/world.old` once the restored world looks right. The backups are on the same disk as the server, so they
do not protect against that disk failing.

Bonsai Trees 4 logs 336 `DataMapLoader` errors at every start, about trees from mods this pack does not have. They are
harmless; ignore them when checking the log for real errors.
