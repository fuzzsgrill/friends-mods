"""Build dist/Mods-for-Friends.zip: a Prism Launcher instance that installs and updates the pack.

Friends import it (Add Instance -> Import -> paste the zip's URL or pick the file). It contains:
  instance.cfg          name, 6 GB memory, and the packwiz pre-launch command
  mmc-pack.json         Minecraft 1.21.1 + NeoForge (version read from pack.toml)
  minecraft/packwiz-installer-bootstrap.jar

Usage: python3 tools/make_prism_zip.py
Re-run only when the NeoForge/Minecraft version or the pack URL changes; mod updates don't need a new zip.
"""
import json
import sys
import tomllib
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "dist" / "Mods-for-Friends.zip"
PACK_URL = "https://raw.githubusercontent.com/fuzzsgrill/friends-mods/main/pack.toml"
BOOTSTRAP_URL = "https://github.com/packwiz/packwiz-installer-bootstrap/releases/download/v0.0.3/packwiz-installer-bootstrap.jar"
NAME = "Mods for Friends"
MAX_MEM_MB = 6144


def qt_ini_string(value: str) -> str:
    """Quote a value the way Qt's QSettings IniFormat writes strings (Prism 12 reads instance.cfg with QSettings)."""
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def instance_cfg() -> str:
    pre_launch = f'"$INST_JAVA" -jar packwiz-installer-bootstrap.jar {PACK_URL}'
    lines = [
        "[General]",
        "ConfigVersion=1.3",
        "InstanceType=OneSix",
        f"name={qt_ini_string(NAME)}",
        "iconKey=default",
        "OverrideCommands=true",
        f"PreLaunchCommand={qt_ini_string(pre_launch)}",
        "OverrideMemory=true",
        "MinMemAlloc=512",
        f"MaxMemAlloc={MAX_MEM_MB}",
    ]
    return "\n".join(lines) + "\n"


def mmc_pack(mc: str, neoforge: str) -> str:
    return json.dumps({
        "components": [
            {"important": True, "uid": "net.minecraft", "version": mc},
            {"uid": "net.neoforged", "version": neoforge},
        ],
        "formatVersion": 1,
    }, indent=4) + "\n"


def main() -> int:
    pack = tomllib.loads((ROOT / "pack.toml").read_text())
    mc, neoforge = pack["versions"]["minecraft"], pack["versions"]["neoforge"]
    with urllib.request.urlopen(BOOTSTRAP_URL, timeout=60) as r:
        bootstrap = r.read()
    if not bootstrap.startswith(b"PK"):
        print("bootstrap download is not a jar", file=sys.stderr)
        return 1
    OUT.parent.mkdir(exist_ok=True)
    fixed = (2026, 1, 1, 0, 0, 0)  # fixed timestamps so rebuilding an unchanged zip gives identical bytes
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in [("instance.cfg", instance_cfg().encode()),
                           ("mmc-pack.json", mmc_pack(mc, neoforge).encode()),
                           ("minecraft/packwiz-installer-bootstrap.jar", bootstrap)]:
            z.writestr(zipfile.ZipInfo(name, fixed), data, zipfile.ZIP_DEFLATED)
    print(f"wrote {OUT.relative_to(ROOT)} (Minecraft {mc}, NeoForge {neoforge}, {OUT.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
