from model import Chapter, Quest, give, item, observe, xp

JDT = "justdirethings:"

CHAPTER = Chapter(
    slug="just_dire_things", title="Just Dire Things", group="departments", icon=JDT + "gooblock_tier1", order=8,
    quests=[
        Quest(
            slug="goo", title="Goo", icon=JDT + "gooblock_tier1", x=0.0, y=0.0,
            description=[
                "Just Dire Things turns ordinary blocks into better ones with goo, for strong tools and tidy little machines.",
                "Craft Primogel Goo, place it and feed it sugar or rotten flesh to wake it up.",
            ],
            tasks=[item(JDT + "gooblock_tier1"), observe(JDT + "gooblock_tier1")], rewards=[give("minecraft:sugar", 8)],
        ),
        Quest(
            slug="ferricore", title="Ferricore", icon=JDT + "ferricore_ingot", x=1.5, y=-1.0,
            description=[
                "Put an iron block against goo that's awake. After about two minutes it becomes Raw Ferricore Ore. Mine that and smelt it.",
                "Goo changes every block that fits around it, then goes back to sleep. Surround it before you feed it.",
            ],
            tasks=[item(JDT + "ferricore_ingot", 4)], rewards=[xp(100)],
        ),
        Quest(
            slug="primal_coal", title="Primal Coal", icon=JDT + "coal_t1", x=1.5, y=1.0,
            description=["The same goo turns coal blocks into Primal Coal, which burns much longer. Higher goo tiers make even better coal."],
            tasks=[item(JDT + "coal_t1", 4)], rewards=[xp(100)],
        ),
        Quest(
            slug="ferricore_tools", title="Better Tools", icon=JDT + "ferricore_pickaxe", x=3.0, y=-1.0,
            description=["Ferricore tools and armor can have abilities added. Most start from a Blank Upgrade (press U on it in JEI) and go on at a Smithing Table. Sneak and right-click with a tool to change its settings."],
            tasks=[item(JDT + "ferricore_pickaxe"), item(JDT + "upgrade_blank")], rewards=[xp(150)],
        ),
        Quest(
            slug="little_machines", title="Little Machines", icon=JDT + "blockbreakert1", x=3.0, y=0.0,
            description=["Simple blocks that do one job each: the Block Breaker breaks what's in front of it and the Block Placer places. Together they make a small automatic farm or miner."],
            tasks=[item(JDT + "blockbreakert1"), item(JDT + "blockplacert1")], rewards=[xp(150)],
        ),
        Quest(
            slug="coal_generator", title="Coal Power", icon=JDT + "generatort1", x=3.0, y=1.0,
            description=["The Simple Coal Generator burns any furnace fuel into FE. Feed it Primal Coal for more power."],
            tasks=[item(JDT + "generatort1")], rewards=[xp(150)],
        ),
        Quest(
            slug="blazegold", title="Blazegold", icon=JDT + "blazegold_ingot", x=4.5, y=0.0,
            description=["Upgrade to Blazebloom Goo with things from the Nether. It turns gold blocks into Blazegold. Feed it nether wart or blaze powder."],
            tasks=[item(JDT + "gooblock_tier2"), item(JDT + "blazegold_ingot", 4)], rewards=[xp(200)],
        ),
        Quest(
            slug="blazejet", title="Lift Off", icon=JDT + "blazejet_wand", x=6.0, y=-1.0,
            description=["The Blazejet Wand blasts you the way you're facing. You take no fall damage while it's in your hand, so don't put it away in mid-air."],
            tasks=[item(JDT + "blazejet_wand")], rewards=[xp(150)],
        ),
        Quest(
            slug="portal_gun", title="Portal Gun", icon=JDT + "portalgun", x=6.0, y=1.0,
            description=["Yes, that kind. Make one out of Blazegold and an Eye of Ender. Left-click shoots a blue portal and right-click an orange one; walk into one to come out of the other."],
            tasks=[item(JDT + "portalgun")], rewards=[xp(200)],
        ),
        Quest(
            slug="celestigem", title="Celestigem", icon=JDT + "celestigem", x=7.5, y=0.0,
            description=["VoidShimmer Goo needs dragon's breath and end stone, and turns diamond blocks into Celestigem. Feed it ender pearls or chorus fruit."],
            tasks=[item(JDT + "gooblock_tier3"), item(JDT + "celestigem", 4)], rewards=[xp(300)],
        ),
        Quest(
            slug="eclipse_alloy", title="Eclipse Alloy", icon=JDT + "eclipsealloy_ingot", x=9.25, y=-1.25,
            shape="gear", size=1.5,
            description=["The last goo, Shadowpulse, is made with things from the Deep Dark and turns netherite blocks into Eclipse Alloy. Feed it sculk."],
            tasks=[item(JDT + "gooblock_tier4"), item(JDT + "eclipsealloy_ingot")],
            rewards=[give("minecraft:diamond", 4), xp(500)],
        ),
        Quest(
            slug="time_wand", title="Time Wand", icon=JDT + "time_wand", x=9.25, y=1.25,
            shape="gear", size=1.5,
            description=[
                "Speed up crops and machines. Shadowpulse Goo turns Budding Amethyst into Budding Time, which has to spend time in the Overworld, the Nether and the End before it grows Time Crystals.",
                "The wand runs on FE and Time Fluid.",
            ],
            tasks=[item(JDT + "time_crystal"), item(JDT + "time_wand")], rewards=[give("minecraft:diamond", 4), xp(500)],
        ),
    ],
)
