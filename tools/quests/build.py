"""Compile quest chapters into FTB Quests 2101.x (Minecraft 1.21.1) SNBT files.

Layout written (the same one FTB Quests writes itself):
  data.snbt               book settings
  chapter_groups.snbt     group IDs, in display order
  chapters/<slug>.snbt    one per chapter: quests, tasks, rewards (no text)
  lang/en_us.snbt         every title and description, keyed <type>.<ID>.<field>

Keys are written in alphabetical order, as FTB does, so a file it rewrites on the server
differs from ours only in line wrapping.
"""
import importlib
import pkgutil
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from model import GROUPS, Chapter, stable_id  # noqa: E402


class Long(int):
    """An int written with FTB's L suffix."""


class Double(float):
    """A float written with FTB's d suffix."""


def _snbt(value, indent=0):
    tab = "\t" * indent
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, Long):
        return f"{int(value)}L"
    if isinstance(value, Double):
        return f"{float(value)}d"
    if isinstance(value, int):
        return str(value)
    if isinstance(value, float):
        return f"{value}d"
    if isinstance(value, str):
        return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'
    if isinstance(value, list):
        if not value:
            return "[ ]"
        inner = "\n".join(f"{tab}\t{_snbt(v, indent + 1)}" for v in value)
        return f"[\n{inner}\n{tab}]"
    if isinstance(value, dict):
        if not value:
            return "{ }"
        inner = "\n".join(f"{tab}\t{k}: {_snbt(value[k], indent + 1)}" for k in sorted(value))
        return f"{{\n{inner}\n{tab}}}"
    raise TypeError(f"cannot write {type(value).__name__} as SNBT")


def text(s: str) -> str:
    """FTB Quests treats & as a formatting code; write a literal & as \\& (the SNBT writer doubles the backslash)."""
    return s.replace("&", "\\&")


def stack(item_id: str) -> dict:
    """An item as FTB Quests 2101 stores it (icons, task items, reward items)."""
    return {"count": 1, "id": item_id}


def icon(item_id: str) -> dict:
    """Icons are item stacks without a count."""
    return {"id": item_id}


def group_id(group: str) -> str:
    return stable_id("group", group)


def _task(ch, q, i, t):
    d = {"id": stable_id(ch.slug, q.slug, "task", str(i)), "type": t.type}
    if t.type == "item":
        d["item"] = stack(t.fields["item"])
        if t.fields["count"] != 1:  # FTB omits the default count of 1
            d["count"] = Long(t.fields["count"])
        d["consume_items"] = False
    elif t.type == "observation":
        # The number is the older key, still written by FTB: the type's position in its ObserveType list.
        field, name, number = next(k for k in (("block", "block", 0), ("tag", "block_tag", 1),
                                               ("entity", "entity_type", 5)) if k[0] in t.fields)
        d["observation_type"] = name
        d["observe_type"] = number
        d["to_observe"] = t.fields[field]
        d["timer"] = Long(0)
    elif t.type == "dimension":
        d["dimension"] = t.fields["dimension"]
    elif t.type == "biome":
        d["biome"] = t.fields["biome"]
    elif t.type == "advancement":
        d["advancement"] = t.fields["advancement"]
        d["criterion"] = ""
    return d


def _reward(ch, q, i, r):
    d = {"id": stable_id(ch.slug, q.slug, "reward", str(i)), "type": r.type}
    if r.type == "item":
        d["item"] = stack(r.fields["item"])
        if r.fields["count"] != 1:
            d["count"] = r.fields["count"]
    elif r.type == "xp":
        d["xp"] = r.fields["xp"]
    return d


def chapter_snbt(ch: Chapter, lang: dict) -> dict:
    cid = stable_id("chapter", ch.slug)
    lang[f"chapter.{cid}.title"] = text(ch.title)
    quests = []
    for q in ch.quests:
        qid = stable_id(ch.slug, q.slug)
        lang[f"quest.{qid}.title"] = text(q.title)
        lang[f"quest.{qid}.quest_desc"] = [text(d) for d in q.description]
        qd = {
            "id": qid,
            "icon": icon(q.icon),
            "x": Double(q.x),
            "y": Double(q.y),
        }
        if q.shape:
            qd["shape"] = q.shape
        if q.size != 1.0:
            qd["size"] = Double(q.size)
        if q.depends:
            qd["dependencies"] = [stable_id(ch.slug, d) for d in q.depends]
        qd["tasks"] = [_task(ch, q, i, t) for i, t in enumerate(q.tasks)]
        if q.rewards:
            qd["rewards"] = [_reward(ch, q, i, r) for i, r in enumerate(q.rewards)]
        quests.append(qd)
    return {
        "id": cid,
        "group": group_id(ch.group),
        "order_index": ch.order,
        "filename": ch.slug,
        "icon": icon(ch.icon),
        "default_quest_shape": "",
        "default_hide_dependency_lines": False,
        "images": [],
        "quest_links": [],
        "quests": quests,
    }


DATA = {
    "version": 13,
    "default_reward_team": False,
    "default_consume_items": False,
    "default_autoclaim_rewards": "disabled",
    "default_quest_shape": "circle",
    "default_quest_disable_jei": False,
    "emergency_items_cooldown": 300,
    "drop_book_on_death": False,
    "drop_loot_crates": False,
    "loot_crate_no_drop": {"boss": 0, "monster": 600, "passive": 4000},
    "disable_gui": False,
    "fallback_locale": "",
    "grid_scale": Double(0.5),
    "hide_excluded_quests": False,
    "pause_game": False,
    "presets": {
        "goal": {"shape": "hexagon", "size": Double(2.0)},
        "info": {"shape": "gear", "size": Double(1.0)},
        "normal": {"shape": "square", "size": Double(1.0)},
    },
    "lock_message": "",
    "progression_mode": "flexible",
    "detection_delay": 20,
    "show_lock_icons": True,
    "verify_on_load": False,
}


def build(chapters, out_dir: Path) -> None:
    out_dir = Path(out_dir)
    if out_dir.exists():
        shutil.rmtree(out_dir)
    (out_dir / "chapters").mkdir(parents=True)
    (out_dir / "lang").mkdir()
    lang = {}
    (out_dir / "data.snbt").write_text(_snbt(DATA) + "\n")
    for g, t in GROUPS:
        lang[f"chapter_group.{group_id(g)}.title"] = text(t)
    groups = {"chapter_groups": [{"id": group_id(g)} for g, _ in GROUPS]}
    (out_dir / "chapter_groups.snbt").write_text(_snbt(groups) + "\n")
    for ch in chapters:
        (out_dir / "chapters" / f"{ch.slug}.snbt").write_text(_snbt(chapter_snbt(ch, lang)) + "\n")
    (out_dir / "lang" / "en_us.snbt").write_text(_snbt(lang) + "\n")


def load_chapters():
    import chapters as pkg
    found = []
    for m in pkgutil.iter_modules(pkg.__path__):
        mod = importlib.import_module(f"chapters.{m.name}")
        if hasattr(mod, "CHAPTER"):
            found.append(mod.CHAPTER)
    order = [g for g, _ in GROUPS]
    return sorted(found, key=lambda c: (order.index(c.group) if c.group in order else len(order), c.order))


if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent.parent / "config/ftbquests/quests"
    chs = load_chapters()
    build(chs, out)
    print(f"built {len(chs)} chapters, {sum(len(c.quests) for c in chs)} quests -> {out}")
