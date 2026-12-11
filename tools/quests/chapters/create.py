from model import Chapter, Quest, give, item, observe, xp

C = "create:"

CHAPTER = Chapter(
    slug="create", title="Create", group="departments", icon=C + "precision_mechanism", order=0,
    quests=[
        Quest(
            slug="goggles", title="See the Numbers", icon=C + "goggles", x=0.0, y=0.0,
            description=[
                "Create machines share rotation from one source, and every machine adds stress. Too much stress and everything stops.",
                "Engineer's Goggles show the speed and stress of whatever you look at. Wear them while you build.",
            ],
            tasks=[item(C + "goggles")], rewards=[give(C + "andesite_alloy", 8)],
        ),
        Quest(
            slug="crush", title="Crush", icon=C + "crushing_wheel", x=1.5, y=-1.5,
            description=["Two Crushing Wheels side by side, spinning into each other, crush raw ore into crushed ore. Smelt or wash that for more metal than raw ore gives."],
            tasks=[item(C + "crushing_wheel", 2)], rewards=[xp(100)],
        ),
        Quest(
            slug="mix", title="Mix", icon=C + "mechanical_mixer", x=1.5, y=0.0,
            description=["A Mechanical Mixer above a Basin mixes recipes. Check JEI: some need heat under the basin."],
            tasks=[item(C + "mechanical_mixer"), item(C + "basin")], rewards=[xp(100)],
        ),
        Quest(
            slug="heat", title="Heat", icon=C + "blaze_burner", x=3.0, y=0.0,
            description=["Capture a blaze with an Empty Blaze Burner, put it under the basin, and feed it fuel to heat recipes."],
            tasks=[item(C + "blaze_burner")], rewards=[xp(150)],
        ),
        Quest(
            slug="brass", title="Brass", icon=C + "brass_ingot", x=4.5, y=0.0,
            description=["Brass comes from mixing copper and zinc in a heated basin. It unlocks Create's precision machines."],
            tasks=[item(C + "brass_ingot", 16)], rewards=[give(C + "brass_ingot", 8)],
        ),
        Quest(
            slug="electron_tube", title="Electron Tube", icon=C + "electron_tube", x=4.5, y=-1.5,
            description=["Electron tubes go into most brass-tier machines."],
            tasks=[item(C + "electron_tube", 4)], rewards=[xp(100)],
        ),
        Quest(
            slug="deployer", title="Deployer", icon=C + "deployer", x=3.0, y=-1.5,
            description=["A Deployer uses whatever it holds, like a player would. It's the key to sequenced assembly."],
            tasks=[item(C + "deployer")], rewards=[xp(150)],
        ),
        Quest(
            slug="arm", title="Robot Arm", icon=C + "mechanical_arm", x=6.0, y=-1.5,
            description=["A Mechanical Arm picks up from one place and drops off at another. Set its points before you place it."],
            tasks=[item(C + "mechanical_arm")], rewards=[xp(150)],
        ),
        Quest(
            slug="steam", title="Full Steam", icon=C + "steam_engine", x=1.5, y=1.5,
            description=["Steam Engines on a heated Fluid Tank of water are Create's big power. More heat and a bigger tank run more engines."],
            tasks=[item(C + "steam_engine", 2), item(C + "fluid_tank", 4)], rewards=[xp(200)],
        ),
        Quest(
            slug="big_crafts", title="Big Crafts", icon=C + "mechanical_crafter", x=3.0, y=1.5,
            description=["Mechanical Crafters chain together for recipes bigger than a crafting table."],
            tasks=[item(C + "mechanical_crafter", 9)], rewards=[xp(150)],
        ),
        Quest(
            slug="vault", title="Vault", icon=C + "item_vault", x=0.0, y=1.5,
            description=["Item Vaults merge into one big storage block that funnels and arms can use."],
            tasks=[item(C + "item_vault", 4)], rewards=[xp(100)],
        ),
        Quest(
            slug="packages", title="Special Delivery", icon=C + "package_frogport", x=4.5, y=1.5,
            description=[
                "Create's logistics: a Packager boxes items into packages, Frogports send them along chain conveyors, and a Stock Ticker lets you order from your whole storage.",
            ],
            tasks=[item(C + "packager"), item(C + "package_frogport", 2), item(C + "stock_ticker")], rewards=[xp(200)],
        ),
        Quest(
            slug="precision", title="Precision", icon=C + "precision_mechanism", x=8.0, y=-0.75,
            shape="gear", size=1.5,
            description=["Precision Mechanisms only come out of sequenced assembly: a line of deployers adding parts to one piece, step after step. Automate it and make 16."],
            tasks=[item(C + "precision_mechanism", 16)], rewards=[give("minecraft:diamond", 4), xp(500)],
        ),
        Quest(
            slug="all_aboard", title="All Aboard", icon=C + "track_station", x=8.0, y=1.5,
            shape="gear", size=1.5,
            description=["Run a train: lay track, build a station, give the train its controls and a schedule. Then look at your station."],
            tasks=[observe(C + "track_station"), item(C + "track", 32), item(C + "schedule")],
            rewards=[give("minecraft:diamond", 4), xp(500)],
        ),
    ],
)
