from model import Chapter, Quest, give, item, observe, xp

O = "oritech:"

CHAPTER = Chapter(
    slug="oritech", title="Oritech", group="departments", icon=O + "pulverizer_block", order=13,
    quests=[
        Quest(
            slug="ores", title="Nickel and Platinum", icon=O + "platinum_ingot", x=0.0, y=0.0,
            description=[
                "Oritech runs on nickel, steel and electrum. Nickel ore from any mod works the same.",
                "Platinum is Oritech's own ore, deep underground in the Overworld and in the End. Old areas get it too, as you walk through them.",
            ],
            tasks=[item(O + "platinum_ingot", 4)], rewards=[xp(100)],
        ),
        Quest(
            slug="coil", title="Magnetic Coil", icon=O + "magnetic_coil", x=1.5, y=0.0,
            description=["Steel and nickel make a Magnetic Coil. Steel can be crafted from iron and coal, or made in any steel machine you already have."],
            tasks=[item(O + "magnetic_coil", 4)], rewards=[xp(100)],
        ),
        Quest(
            slug="motor", title="Motors", icon=O + "motor", x=3.0, y=0.0,
            description=["Motors drive almost every Oritech machine. Each needs coils, nickel and steel."],
            tasks=[item(O + "motor", 2)], rewards=[xp(150)],
        ),
        Quest(
            slug="generator", title="Basic Generator", icon=O + "basic_generator_block", x=1.5, y=-1.25,
            description=["Burns furnace fuel to make power for your machines. Use Oritech's own energy pipes or any cable from the pack."],
            tasks=[item(O + "basic_generator_block"), item(O + "energy_pipe", 8)], rewards=[give("minecraft:coal_block", 4)],
        ),
        Quest(
            slug="pulverizer", title="Pulverizer", icon=O + "pulverizer_block", x=4.5, y=-1.25,
            description=["Grinds ore into dust, for more ingots from each ore."],
            tasks=[item(O + "pulverizer_block")], rewards=[xp(200)],
        ),
        Quest(
            slug="foundry", title="Foundry", icon=O + "foundry_block", x=4.5, y=0.0,
            description=["Oritech's alloy machine: iron and coal dust become steel, and gold and redstone become electrum. Electrum can also be crafted by hand to get started."],
            tasks=[item(O + "foundry_block")], rewards=[xp(200)],
        ),
        Quest(
            slug="powered_furnace", title="Powered Furnace", icon=O + "powered_furnace_block", x=4.5, y=1.25,
            description=["A fast electric furnace. Its recipe takes silicon or a platinum ingot."],
            tasks=[item(O + "powered_furnace_block")], rewards=[xp(200)],
        ),
        Quest(
            slug="pipes", title="Item Pipes", icon=O + "item_pipe", x=1.5, y=1.25,
            description=["Nickel item pipes pull from machines and push into the next one. The Oritech wrench turns pipe sides on and off."],
            tasks=[item(O + "item_pipe", 8), item(O + "wrench")], rewards=[xp(100)],
        ),
        Quest(
            slug="oritech_master", title="Oritech Workshop", icon=O + "foundry_block", x=6.25, y=0.0,
            shape="gear", size=1.5,
            description=["Power, grinding, alloys and smelting. Look at your generator, Pulverizer, Foundry and Powered Furnace. Next up are Oritech's bigger multiblocks, like the Assembler and the laser drills."],
            tasks=[observe(O + "basic_generator_block"), observe(O + "pulverizer_block"), observe(O + "foundry_block"), observe(O + "powered_furnace_block")],
            rewards=[give("minecraft:diamond", 4), xp(500)],
        ),
    ],
)
