from model import Chapter, Quest, give, item, observe, xp

E = "enderio:"

CHAPTER = Chapter(
    slug="ender_io", title="Ender IO", group="departments", icon=E + "alloy_smelter", order=12,
    quests=[
        Quest(
            slug="grains", title="Grains of Infinity", icon=E + "grains_of_infinity", x=0.0, y=0.0,
            description=[
                "Nearly every Ender IO machine needs Grains of Infinity. Light a fire on top of deepslate in the Overworld: when the fire goes out, the deepslate turns to cobblestone and sometimes drops grains.",
                "A fire on bedrock gives more. Later, a SAG Mill makes them from cobbled deepslate.",
            ],
            tasks=[item(E + "grains_of_infinity", 8)], rewards=[xp(100)],
        ),
        Quest(
            slug="chassis", title="Machine Parts", icon=E + "void_chassis", x=1.5, y=0.0,
            description=["The Void Chassis is the body of every machine, and the Infinity Bimetal Gear makes it turn. Both need Grains of Infinity."],
            tasks=[item(E + "void_chassis"), item(E + "iron_gear")], rewards=[xp(100)],
        ),
        Quest(
            slug="stirling", title="Stirling Generator", icon=E + "stirling_generator", x=3.0, y=-1.25,
            description=["Ender IO machines run on power. The Stirling Generator burns coal, wood or any furnace fuel to make it. Any other power from the pack works too."],
            tasks=[item(E + "stirling_generator")], rewards=[give("minecraft:coal_block", 4)],
        ),
        Quest(
            slug="alloy_smelter", title="The Alloy Smelter", icon=E + "alloy_smelter", x=3.0, y=0.0,
            description=[
                "The Alloy Smelter melts up to three ingredients into an alloy. It also works as a powered furnace.",
                "Iron and copper make Conductive Alloy, and copper and redstone make Redstone Alloy.",
            ],
            tasks=[item(E + "alloy_smelter"), item(E + "conductive_alloy_ingot", 8), item(E + "redstone_alloy_ingot", 4)],
            rewards=[xp(200)],
        ),
        Quest(
            slug="better_alloys", title="Better Alloys", icon=E + "energetic_alloy_ingot", x=4.5, y=0.0,
            description=[
                "Energetic Alloy: Conductive Alloy, gold and redstone.",
                "Dark Steel: iron, coal dust and obsidian. It makes strong tools and armour.",
            ],
            tasks=[item(E + "energetic_alloy_ingot", 4), item(E + "dark_steel_ingot", 4)], rewards=[xp(200)],
        ),
        Quest(
            slug="vibrant", title="Vibrant Alloy", icon=E + "vibrant_alloy_ingot", x=6.0, y=0.0,
            description=["Energetic Alloy, an ender pearl and glowstone. The best alloy, used in the top-tier machines and the Staff of Travelling."],
            tasks=[item(E + "vibrant_alloy_ingot", 4)], rewards=[give("minecraft:ender_pearl", 4)],
        ),
        Quest(
            slug="sag_mill", title="SAG Mill", icon=E + "sag_mill", x=3.0, y=1.25,
            description=["The SAG Mill grinds ores into dust for extra ingots, and makes silicon, coal dust and Grains of Infinity. Grinding balls in its side slot give even more."],
            tasks=[item(E + "sag_mill")], rewards=[xp(150)],
        ),
        Quest(
            slug="capacitors", title="Capacitors", icon=E + "basic_capacitor", x=1.5, y=1.25,
            description=["Capacitors upgrade machines: put one in a machine's capacitor slot to make it faster. A Capacitor Bank stores power."],
            tasks=[item(E + "basic_capacitor"), item(E + "basic_capacitor_bank")], rewards=[xp(150)],
        ),
        Quest(
            slug="conduits", title="Conduits", icon=E + "conduit_binder", x=4.5, y=1.25,
            description=[
                "One conduit block can carry power, items, fluids and redstone side by side. Smelt Conduit Binder Composite to get the binder, then craft conduits with alloys.",
                "The Yeta Wrench sets which way each conduit sends things.",
            ],
            tasks=[item(E + "conduit_binder", 8), item(E + "yeta_wrench")], rewards=[xp(150)],
        ),
        Quest(
            slug="ender_io_master", title="Ender Engineer", icon=E + "staff_of_travelling", x=7.75, y=0.0,
            shape="gear", size=1.5,
            description=["Hold the Staff of Travelling and right-click to teleport where you look. Travel Anchors let you jump between them. Look at your Alloy Smelter and SAG Mill too."],
            tasks=[item(E + "staff_of_travelling"), observe(E + "alloy_smelter"), observe(E + "sag_mill")],
            rewards=[give("minecraft:diamond", 4), xp(500)],
        ),
    ],
)
