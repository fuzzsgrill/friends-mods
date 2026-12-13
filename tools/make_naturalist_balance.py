"""Build mods/friends-naturalist-balance.jar: a data-only mod that tones down Naturalist's aggressive animals.

Naturalist's own config can only remove a species, not weaken it. Once a second this gives each newly
loaded animal in DANGEROUS permanent attribute modifiers, then tags it so it is only done once.
Percentages are used so they keep working when Naturalist changes its base stats.
Not covered: venom and other status effects, which are not attributes.

Usage: python3 tools/make_naturalist_balance.py && packwiz refresh
"""
import json
import zipfile
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "mods" / "friends-naturalist-balance.jar"
MODID = "friends_naturalist_balance"
VERSION = "1.0.0"
DAMAGE = -0.40  # 40% less attack damage
HEALTH = -0.25  # 25% less health
DANGEROUS = [
    "alligator", "bear", "black_bear", "boar", "desert_scorpion", "elephant", "great_white_shark", "hippo",
    "jungle_scorpion", "komodo_dragon", "lion", "mammoth", "ostrich", "piranha", "rhino", "snake", "tiger", "vulture",
]

TOML = f'''modLoader="lowcodefml"
loaderVersion="[1,)"
license="MIT"
[[mods]]
modId="{MODID}"
version="{VERSION}"
displayName="Friends: Naturalist Balance"
description="Naturalist's aggressive animals deal less damage and have less health."
[[dependencies.{MODID}]]
modId="naturalist"
type="required"
versionRange="[2.0.7,)"
ordering="AFTER"
side="BOTH"
'''
APPLY = f"""attribute @s minecraft:generic.attack_damage modifier add {MODID}:damage {DAMAGE} add_multiplied_total
attribute @s minecraft:generic.max_health modifier add {MODID}:health {HEALTH} add_multiplied_total
tag @s add {MODID}
"""
LOOP = f"""execute as @e[type=#{MODID}:dangerous,tag=!{MODID}] run function {MODID}:apply
schedule function {MODID}:loop 1s replace
"""


def main() -> None:
    data = f"data/{MODID}"
    files = {
        "META-INF/neoforge.mods.toml": TOML,
        "pack.mcmeta": json.dumps({"pack": {"description": "Naturalist balance", "pack_format": 48}}),
        f"{data}/function/apply.mcfunction": APPLY,
        f"{data}/function/loop.mcfunction": LOOP,
        f"{data}/tags/entity_type/dangerous.json": json.dumps(
            {"values": [{"id": f"naturalist:{m}", "required": False} for m in DANGEROUS]}, indent=1),
        "data/minecraft/tags/function/load.json": json.dumps({"values": [f"{MODID}:loop"]}),
    }
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for name, text in files.items():
            z.writestr(zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0)), text, zipfile.ZIP_DEFLATED)
    print(f"wrote {OUT.name}: {len(DANGEROUS)} animals, damage {DAMAGE:+.0%}, health {HEALTH:+.0%}")


if __name__ == "__main__":
    main()
