from model import Chapter, Quest, give, item, observe, xp

MA = "mysticalagriculture:"

CHAPTER = Chapter(
    slug="mystical_agriculture", title="Mystical Agriculture", group="departments", icon=MA + "inferium_essence", order=7,
    quests=[
        Quest(
            slug="prosperity", title="Prosperity", icon=MA + "prosperity_shard", x=0.0, y=-1.0,
            description=[
                "Mystical Agriculture lets you grow iron, diamonds and most other resources as crops.",
                "It starts with Prosperity Shards, from Prosperity Ore below Y 24. The ore is only in places nobody had visited before the mod was added, so explore somewhere new.",
            ],
            tasks=[item(MA + "prosperity_shard", 8)], rewards=[xp(100)],
        ),
        Quest(
            slug="inferium", title="Inferium", icon=MA + "inferium_essence", x=0.0, y=1.0,
            description=["Inferium Essence is what everything here is made from. Mine Inferium Ore to get your first batch, then grow it."],
            tasks=[item(MA + "inferium_essence", 16)], rewards=[xp(100)],
        ),
        Quest(
            slug="inferium_seeds", title="Inferium Farm", icon=MA + "inferium_seeds", x=1.5, y=1.0,
            description=[
                "Surround wheat seeds with 8 Inferium Essence to make Inferium Seeds, then plant them like wheat.",
                "Crouching next to them doesn't speed them up. Growth Accelerators under the farmland do.",
            ],
            tasks=[item(MA + "inferium_seeds"), observe(MA + "inferium_crop")], rewards=[give("minecraft:bone_meal", 16)],
        ),
        Quest(
            slug="infusion_crystal", title="Better Essence", icon=MA + "infusion_crystal", x=1.5, y=-1.0,
            description=[
                "Put an Infusion Crystal in the middle of a crafting grid with 4 essence around it to make 1 essence of the next tier. The crystal isn't used up, but it wears out.",
                "The tiers are Inferium, Prudentium, Tertium, Imperium and Supremium.",
            ],
            tasks=[item(MA + "infusion_crystal"), item(MA + "prudentium_essence", 4)], rewards=[xp(150)],
        ),
        Quest(
            slug="infusion_altar", title="The Altar", icon=MA + "infusion_altar", x=3.0, y=0.0,
            description=[
                "Seeds are made at an Infusion Altar with 8 Infusion Pedestals around it. Place the altar and it shows you where the pedestals go.",
            ],
            tasks=[item(MA + "infusion_altar"), item(MA + "infusion_pedestal", 8)], rewards=[xp(150)],
        ),
        Quest(
            slug="first_resource", title="Grow Some Coal", icon=MA + "coal_seeds", x=4.5, y=0.0,
            description=[
                "Put a Prosperity Seed Base on the altar, and 4 coal and 4 Prudentium Essence on the pedestals, taking turns. Then give the altar a redstone signal, like a lever.",
                "Other seeds work the same way. Look them up in JEI: each one needs its own tier of essence.",
            ],
            tasks=[item(MA + "coal_seeds")], rewards=[give(MA + "prosperity_seed_base")],
        ),
        Quest(
            slug="iron_crop", title="Iron Harvest", icon=MA + "iron_seeds", x=6.0, y=-1.0,
            description=["Iron needs Tertium Essence, one tier up. Once it's growing, 8 Iron Essence craft into 6 iron ingots."],
            tasks=[item(MA + "iron_seeds"), item(MA + "iron_essence", 8)], rewards=[xp(200)],
        ),
        Quest(
            slug="extractor", title="Endless Shards", icon="xycraft_machines:extractor", x=6.0, y=1.0,
            description=[
                "Prosperity Shards have no crop, but XyCraft's Extractor can make them forever. Mine a Prosperity Ore block with Silk Touch and place it with water next to one of its sides. Water under or over the ore does not count.",
                "Put the Extractor against the ore and a chest behind the Extractor. It makes 1 shard a minute and never uses up the ore.",
                "Its aluminum and kivi are below Y 60, also only in new land. Look at your Extractor to finish.",
            ],
            tasks=[item("xycraft_machines:extractor"), observe("xycraft_machines:extractor")], rewards=[give(MA + "prosperity_shard", 4), xp(200)],
        ),
        Quest(
            slug="supremium", title="Supremium", icon=MA + "supremium_essence", x=7.5, y=0.0,
            description=["The top of the ladder. One Supremium Essence is worth 256 Inferium, so you'll want a big farm. Diamond and netherite seeds need it."],
            tasks=[item(MA + "supremium_essence", 4)], rewards=[xp(300)],
        ),
        Quest(
            slug="resource_farm", title="Resource Farm", icon=MA + "diamond_seeds", x=9.25, y=-1.25,
            shape="gear", size=1.5,
            description=["A farm that feeds your whole base. Plant inferium, coal, iron and diamond, and look at each one."],
            tasks=[observe(MA + "inferium_crop"), observe(MA + "coal_crop"), observe(MA + "iron_crop"), observe(MA + "diamond_crop")],
            rewards=[give("minecraft:diamond", 4), xp(500)],
        ),
        Quest(
            slug="master_crystal", title="Never Breaks", icon=MA + "master_infusion_crystal", x=9.25, y=1.25,
            shape="gear", size=1.5,
            description=["A Master Infusion Crystal never wears out. Craft it once and you're set."],
            tasks=[item(MA + "master_infusion_crystal")], rewards=[give("minecraft:diamond", 4), xp(500)],
        ),
        Quest(
            slug="potted_essence", title="Potted Essence", icon=MA + "inferium_farmland", x=3.0, y=2.0,
            description=[
                "Mystical Agriculture seeds grow in Botany Pots too, if the soil is right: use essence farmland of the seed's own tier or better.",
                "Use an essence on farmland to change it. You need Silk Touch to pick the farmland up.",
            ],
            tasks=[item(MA + "inferium_farmland"), item("botanypots:terracotta_hopper_botany_pot")], rewards=[give(MA + "inferium_essence", 16)],
        ),
    ],
)
