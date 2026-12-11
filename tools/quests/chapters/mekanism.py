from model import Chapter, Quest, give, item, xp

M = "mekanism:"

CHAPTER = Chapter(
    slug="mekanism", title="Mekanism", group="departments", icon=M + "digital_miner", order=1,
    quests=[
        Quest(
            slug="infuser", title="Where It Starts", icon=M + "metallurgic_infuser", x=0.0, y=0.0,
            description=[
                "Mekanism is powered machines that multiply your ore and automate everything after. It runs on FE.",
                "Most of its parts start in the Metallurgic Infuser, which infuses metals with redstone, carbon and more. Start with steel and Infused Alloy.",
            ],
            tasks=[item(M + "metallurgic_infuser")], rewards=[give(M + "ingot_osmium", 8)],
        ),
        Quest(
            slug="circuits", title="Circuits", icon=M + "basic_control_circuit", x=1.5, y=1.5,
            description=["Control circuits go into almost every Mekanism machine. Infuse osmium with redstone to make them."],
            tasks=[item(M + "basic_control_circuit", 4)], rewards=[xp(50)],
        ),
        Quest(
            slug="two_x", title="2x", icon=M + "enrichment_chamber", x=1.5, y=-1.5,
            description=["Ore processing starts at 2x: the Enrichment Chamber turns one raw ore into two dusts. Smelt the dusts."],
            tasks=[item(M + "enrichment_chamber")], rewards=[xp(100)],
        ),
        Quest(
            slug="three_x", title="3x", icon=M + "purification_chamber", x=3.0, y=-1.5,
            description=["3x: the Purification Chamber makes clumps. Feed it oxygen, which an Electrolytic Separator splits from water."],
            tasks=[item(M + "purification_chamber"), item(M + "electrolytic_separator")], rewards=[xp(150)],
        ),
        Quest(
            slug="four_x", title="4x", icon=M + "chemical_injection_chamber", x=4.5, y=-1.5,
            description=["4x: the Chemical Injection Chamber, fed hydrogen chloride, makes shards."],
            tasks=[item(M + "chemical_injection_chamber")], rewards=[xp(200)],
        ),
        Quest(
            slug="five_x", title="5x", icon=M + "chemical_crystallizer", x=6.0, y=-1.5,
            description=["5x: dissolve ore into slurry, wash it, then crystallize it."],
            tasks=[item(M + "chemical_dissolution_chamber"), item(M + "chemical_washer"), item(M + "chemical_crystallizer")],
            rewards=[xp(250)],
        ),
        Quest(
            slug="pipes", title="Plumbing", icon=M + "basic_universal_cable", x=3.0, y=1.5,
            description=["Universal Cables carry power, Mechanical Pipes carry fluids, and Logistical Transporters carry items. Use a Configurator to set which side of a machine does what."],
            tasks=[item(M + "basic_universal_cable", 8), item(M + "basic_logistical_transporter", 8), item(M + "configurator")],
            rewards=[xp(100)],
        ),
        Quest(
            slug="factories", title="Factories", icon=M + "basic_enriching_factory", x=3.0, y=0.0,
            description=["A Factory runs several operations side by side. A Tier Installer upgrades a machine into a factory in place."],
            tasks=[item(M + "basic_enriching_factory"), item(M + "basic_tier_installer")], rewards=[xp(150)],
        ),
        Quest(
            slug="refined_obsidian", title="Refined Obsidian", icon=M + "ingot_refined_obsidian", x=4.5, y=0.0,
            description=["Refined obsidian is Mekanism's high-end metal."],
            tasks=[item(M + "ingot_refined_obsidian", 8)], rewards=[xp(150)],
        ),
        Quest(
            slug="tools", title="Tooled Up", icon="mekanismtools:refined_obsidian_pickaxe", x=6.0, y=0.0,
            description=["Mekanism Tools adds gear in Mekanism's metals. Make a refined obsidian pickaxe."],
            tasks=[item("mekanismtools:refined_obsidian_pickaxe")], rewards=[xp(100)],
        ),
        Quest(
            slug="jetpack", title="Lift Off", icon=M + "jetpack", x=4.5, y=1.5,
            description=["A Jetpack runs on hydrogen, which the Electrolytic Separator also makes. Fill it and fly."],
            tasks=[item(M + "jetpack")], rewards=[xp(150)],
        ),
        Quest(
            slug="digital_miner", title="Digital Miner", icon=M + "digital_miner", x=6.0, y=1.5,
            description=["The Digital Miner mines what you filter for, in a big radius around it, while you do something else."],
            tasks=[item(M + "digital_miner")], rewards=[xp(250)],
        ),
        Quest(
            slug="shards", title="Shard Line", icon=M + "shard_iron", x=8.0, y=-1.5,
            shape="gear", size=1.5,
            description=["Prove a running 4x line: bring 64 iron shards. Only the Chemical Injection Chamber makes them."],
            tasks=[item(M + "shard_iron", 64)], rewards=[give("minecraft:diamond", 4), xp(500)],
        ),
        Quest(
            slug="ultimate_factory", title="Ultimate Factory", icon=M + "ultimate_enriching_factory", x=8.0, y=0.75,
            shape="gear", size=1.5,
            description=["An Ultimate Enriching Factory: the top factory tier, nine operations at once. Every tier before it has to be built first."],
            tasks=[item(M + "ultimate_enriching_factory")], rewards=[give("minecraft:diamond", 4), xp(500)],
        ),
    ],
)
