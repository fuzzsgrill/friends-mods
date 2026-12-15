import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from model import CHALLENGE_GROUP, Chapter, Quest, biome, checkmark, item, observe, observe_entity, observe_tag, stable_id  # noqa: E402
from build import build, load_chapters  # noqa: E402
from check import check  # noqa: E402
from roundtrip import diff, parse  # noqa: E402


def chapter(slug="test", group="departments", quests=None, title="Test"):
    return Chapter(slug=slug, title=title, group=group, icon="minecraft:book", order=0,
                   quests=quests or [])


def quest(slug="q1", title="Q", tasks=None, depends=None, shape="", description=None):
    return Quest(slug=slug, title=title, description=description or ["d"], icon="minecraft:book", x=0.0, y=0.0,
                 tasks=tasks if tasks is not None else [item("minecraft:oak_log", 4)],
                 depends=depends or [], shape=shape)


def built(ch):
    """(chapter file text, lang file text) for one chapter."""
    with tempfile.TemporaryDirectory() as d:
        build([ch], Path(d))
        return ((Path(d) / "chapters" / f"{ch.slug}.snbt").read_text(),
                (Path(d) / "lang" / "en_us.snbt").read_text())


def ids(text):
    return re.findall(r'id: "([0-9A-F]{16})"', text)


class IdTests(unittest.TestCase):
    def test_ids_stable_across_title_change(self):
        a, _ = built(chapter(quests=[quest(title="Original title")]))
        b, _ = built(chapter(quests=[quest(title="Renamed title")]))
        self.assertEqual(ids(a), ids(b))
        self.assertTrue(ids(a))

    def test_ids_are_positive_longs(self):
        # FTB Quests 2101 replaces IDs whose first hex digit is 8-F with random ones,
        # which breaks dependencies and players' saved progress.
        for i in range(500):
            self.assertIn(stable_id("x", str(i))[0], "01234567")


class FormatTests(unittest.TestCase):
    def test_chapter_shape(self):
        text, _ = built(chapter(slug="welcome", group="start_here", quests=[quest()]))
        self.assertIn('filename: "welcome"', text)
        self.assertRegex(text, r'group: "[0-7][0-9A-F]{15}"')
        self.assertIn('type: "item"', text)
        self.assertIn("count: 4L", text)
        self.assertIn("consume_items: false", text)

    def test_items_and_icons_are_stacks(self):
        # Plain-string icons are silently dropped by FTB Quests 2101.
        data = parse(built(chapter(quests=[quest()]))[0])
        self.assertEqual(data["icon"], {"id": "minecraft:book"})
        q = data["quests"][0]
        self.assertEqual(q["icon"], {"id": "minecraft:book"})
        self.assertEqual(q["tasks"][0]["item"], {"count": 1, "id": "minecraft:oak_log"})

    def test_text_lives_in_lang_file(self):
        text, lang = built(chapter(quests=[quest(title="Hello", description=["World"])]))
        self.assertNotIn("Hello", text)
        self.assertNotIn("World", text)
        table = parse(lang)
        qid = stable_id("test", "q1")
        self.assertEqual(table[f"quest.{qid}.title"], "Hello")
        self.assertEqual(table[f"quest.{qid}.quest_desc"], ["World"])

    def test_observe_tag(self):
        data = parse(built(chapter(quests=[quest(tasks=[observe_tag("minecraft:logs")])]))[0])
        t = data["quests"][0]["tasks"][0]
        self.assertEqual((t["observation_type"], t["to_observe"]), ("block_tag", "minecraft:logs"))

    def test_observe_entity(self):
        data = parse(built(chapter(quests=[quest(tasks=[observe_entity("minecraft:polar_bear")])]))[0])
        t = data["quests"][0]["tasks"][0]
        self.assertEqual((t["observation_type"], t["observe_type"], t["to_observe"]),
                         ("entity_type", 5, "minecraft:polar_bear"))

    def test_observed_block_needs_no_item(self):
        ch = chapter(quests=[quest(tasks=[observe("minecraft:wheat")])])
        self.assertEqual(check([ch], {"minecraft:book"}, known_blocks={"minecraft:wheat"}), [])
        self.assertEqual(len(check([ch], {"minecraft:book"}, known_blocks=set())), 1)

    def test_unknown_entity_reported(self):
        ch = chapter(quests=[quest(tasks=[observe_entity("minecraft:unicorn")])])
        errors = check([ch], {"minecraft:book"}, known_entities={"minecraft:polar_bear"})
        self.assertEqual(errors, ["test/q1: creature minecraft:unicorn does not exist"])

    def test_ampersand_escaped_in_text(self):
        # FTB Quests reads & as a formatting code; a literal & must be written \& (\\& inside SNBT).
        _, lang = built(chapter(title="Sound & Music",
                                quests=[quest(title="Q & A", description=["Lights & sound."])]))
        self.assertIn('"Sound \\\\& Music"', lang)
        self.assertIn('"Q \\\\& A"', lang)
        self.assertIn('"Lights \\\\& sound."', lang)
        self.assertNotRegex(lang, r'[^\\]& ')

    def test_biome_task(self):
        data = parse(built(chapter(quests=[quest(tasks=[biome("minecraft:plains")])]))[0])
        self.assertEqual(data["quests"][0]["tasks"][0]["biome"], "minecraft:plains")

    def test_roundtrip_parser_reads_our_output(self):
        text, lang = built(chapter(quests=[quest()]))
        self.assertEqual(list(diff(parse(text), parse(text))), [])
        self.assertTrue(parse(lang))


class CheckTests(unittest.TestCase):
    def test_unknown_item_fails(self):
        ch = chapter(quests=[quest(slug="needs_stone", tasks=[item("minecraft:stonee")])])
        errors = check([ch], known_items={"minecraft:stone", "minecraft:book"})
        self.assertEqual(len(errors), 1)
        self.assertIn("minecraft:stonee", errors[0])

    def test_observe_requires_placeable_block(self):
        ch = chapter(quests=[quest(tasks=[observe("minecraft:diamond")])])
        errors = check([ch], known_items={"minecraft:diamond", "minecraft:book"}, known_blocks={"minecraft:stone"})
        self.assertTrue(any("not a placeable block" in e for e in errors))

    def test_cross_chapter_dependency_rejected(self):
        ch = chapter(quests=[quest(depends=["elsewhere"])])
        errors = check([ch], known_items={"minecraft:oak_log", "minecraft:book"})
        self.assertTrue(any("not a quest in this chapter" in e for e in errors))

    def test_challenge_track_has_no_dependencies(self):
        ch = chapter(group=CHALLENGE_GROUP, quests=[quest("a"), quest("b", depends=["a"])])
        errors = check([ch], known_items={"minecraft:oak_log", "minecraft:book"})
        self.assertTrue(any("must not have dependencies" in e for e in errors))

    def test_checkmark_not_on_capstone(self):
        ch = chapter(quests=[quest(tasks=[checkmark()], shape="gear")])
        errors = check([ch], known_items={"minecraft:book"})
        self.assertTrue(any("capstone uses a checkmark" in e for e in errors))

    def test_duplicate_slug_rejected(self):
        ch = chapter(quests=[quest("a"), quest("a")])
        errors = check([ch], known_items={"minecraft:oak_log", "minecraft:book"})
        self.assertTrue(any("duplicate quest slug" in e for e in errors))

    def test_unknown_biome_fails(self):
        ch = chapter(quests=[quest(tasks=[biome("x:nowhere")])])
        errors = check([ch], known_items={"minecraft:book"}, known_biomes={"x:somewhere"})
        self.assertTrue(any("biome x:nowhere does not exist" in e for e in errors))

    def test_loader_requires_lang_key(self):
        import zipfile
        from check import load_known_items
        with tempfile.TemporaryDirectory() as d:
            jar = Path(d) / "fake.jar"
            with zipfile.ZipFile(jar, "w") as z:
                z.writestr("assets/x/models/item/real.json", "{}")
                z.writestr("assets/x/models/item/ghost.json", "{}")
                z.writestr("assets/x/lang/en_us.json", '{"item.x.real": "Real"}')
            self.assertEqual(load_known_items([jar]), {"x:real"})


class BookTests(unittest.TestCase):
    """Rules for the real chapters in chapters/."""

    def test_chapter_slugs_and_orders_unique(self):
        chs = load_chapters()
        slugs = [c.slug for c in chs]
        self.assertEqual(len(slugs), len(set(slugs)), slugs)
        keys = [(c.group, c.order) for c in chs]
        self.assertEqual(len(keys), len(set(keys)), keys)

    def test_start_here_has_no_dependencies(self):
        # Locks on item-held quests force players who went their own way to re-craft things.
        for ch in load_chapters():
            if ch.group == "start_here":
                for q in ch.quests:
                    self.assertEqual(q.depends, [], f"{ch.slug}/{q.slug}")

    def test_each_department_has_one_or_two_capstones(self):
        for ch in load_chapters():
            if ch.group == "departments":
                caps = [q.slug for q in ch.quests if q.shape == "gear"]
                self.assertIn(len(caps), (1, 2), f"{ch.slug} has capstones {caps}")


if __name__ == "__main__":
    unittest.main()
