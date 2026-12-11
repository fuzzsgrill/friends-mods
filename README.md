# Mods for Friends

NeoForge 1.21.1 (NeoForge 21.1.268) modpack, managed with [packwiz](https://packwiz.infra.link/).

Pack URL (players and the server both install from this):

```
https://raw.githubusercontent.com/fuzzsgrill/friends-mods/main/pack.toml
```

Server: `76.154.214.201:14192` (whitelisted).

## Players: auto-updating Prism Launcher instance

1. Create a **new** instance: Minecraft 1.21.1, NeoForge 21.1.268. Start from an empty
   instance rather than an old `.mrpack` one, so old mod files don't linger next to
   updated ones.
2. Download `packwiz-installer-bootstrap.jar` from
   https://github.com/packwiz/packwiz-installer-bootstrap/releases and put it in the
   instance's `minecraft` folder (Prism: right-click the instance → Folder).
3. Edit the instance → Settings → Custom commands → tick **Custom commands** and set
   **Pre-launch command** to:

   ```
   "$INST_JAVA" -jar packwiz-installer-bootstrap.jar https://raw.githubusercontent.com/fuzzsgrill/friends-mods/main/pack.toml
   ```

4. Give the instance 6–8 GB of memory (Settings → Java).
5. Launch. Every launch checks the pack and downloads only what changed.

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

FTB Quests, FTB Library, FTB Teams and Architectury come from CurseForge
(`packwiz curseforge`); everything else is Modrinth.

Commit and push to `main`; players get it on their next launch, and the server on its
next restart. Wait until `https://raw.githubusercontent.com/fuzzsgrill/friends-mods/main/pack.toml`
shows the new `hash = ` line before restarting the server (GitHub caches for a few minutes).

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
