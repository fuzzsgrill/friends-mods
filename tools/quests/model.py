"""Quest data model for the Mods for Friends FTB Quests book."""
import hashlib
from dataclasses import dataclass, field

GROUPS = [
    ("start_here", "Start Here"),
    ("departments", "Departments"),
    ("challenge", "Challenges"),
]

# The challenge track's group: quests in it never depend on each other.
CHALLENGE_GROUP = "challenge"


def stable_id(*parts: str) -> str:
    """16 uppercase hex chars, stable for the same slugs (FTB stores progress by ID).

    FTB Quests 2101.x replaces any ID that is negative as a signed 64-bit number (first hex
    digit 8-F) with a random one, so the top bit is cleared.
    """
    h = int(hashlib.sha1(("friends-mods:" + ":".join(parts)).encode()).hexdigest()[:16], 16)
    return format(h & 0x7FFF_FFFF_FFFF_FFFF, "016X")


@dataclass
class Task:
    type: str
    fields: dict = field(default_factory=dict)


@dataclass
class Reward:
    type: str
    fields: dict = field(default_factory=dict)


def item(id: str, count: int = 1) -> Task:
    return Task("item", {"item": id, "count": count})


def dimension(dim: str) -> Task:
    return Task("dimension", {"dimension": dim})


def observe(block_id: str) -> Task:
    return Task("observation", {"block": block_id})


def observe_tag(tag: str) -> Task:
    """Look at any block in a block tag (e.g. every colour of a Devices laptop)."""
    return Task("observation", {"tag": tag})


def observe_entity(entity_id: str) -> Task:
    """Look at a creature (an entity ID like "minecraft:polar_bear")."""
    return Task("observation", {"entity": entity_id})


def biome(biome_id: str) -> Task:
    """Stand in a biome (an ID like "biomeswevegone:sakura_grove")."""
    return Task("biome", {"biome": biome_id})


def checkmark() -> Task:
    return Task("checkmark")


def advancement(adv_id: str) -> Task:
    return Task("advancement", {"advancement": adv_id})


def give(id: str, count: int = 1) -> Reward:
    return Reward("item", {"item": id, "count": count})


def xp(amount: int) -> Reward:
    return Reward("xp", {"xp": amount})


@dataclass
class Quest:
    slug: str
    title: str
    description: list
    icon: str
    x: float
    y: float
    tasks: list
    rewards: list = field(default_factory=list)
    depends: list = field(default_factory=list)
    shape: str = ""
    size: float = 1.0


@dataclass
class Chapter:
    slug: str
    title: str
    group: str
    icon: str
    order: int
    quests: list
