from model import Chapter, Quest, give, item, observe, xp

IE = "immersiveengineering:"

CHAPTER = Chapter(
    slug="immersive_engineering", title="Immersive Engineering", group="departments", icon=IE + "hammer", order=10,
    quests=[
        Quest(
            slug="manual", title="Read the Manual", icon=IE + "manual", x=0.0, y=0.0,
            description=[
                "Immersive Engineering is about big machines you build block by block. The Engineer's Manual (a book and a lever) shows how to build every one.",
                "You also need an Engineer's Hammer. Hitting a finished structure with it turns it into a machine.",
            ],
            tasks=[item(IE + "manual"), item(IE + "hammer")], rewards=[xp(100)],
        ),
        Quest(
            slug="new_metals", title="Silver and Nickel", icon=IE + "raw_silver", x=0.0, y=2.0,
            description=["Two new metals. Their ores are only in places nobody had visited before the mod was added, so explore somewhere new."],
            tasks=[item(IE + "raw_silver", 8), item(IE + "raw_nickel", 8)], rewards=[xp(150)],
        ),
        Quest(
            slug="coke_oven", title="Coke Oven", icon=IE + "cokebrick", x=1.5, y=0.0,
            description=[
                "Stack 27 Coke Bricks into a solid 3x3x3 cube and hit the middle of one side with the hammer.",
                "It slowly turns coal into Coal Coke and fills up with Creosote Oil. Build two or three, because it takes its time.",
            ],
            tasks=[observe(IE + "coke_oven")], rewards=[give("minecraft:coal", 32)],
        ),
        Quest(
            slug="treated_wood", title="Treated Wood", icon=IE + "treated_wood_horizontal", x=3.0, y=-1.0,
            description=[
                "Put an empty bucket in the Coke Oven to collect Creosote Oil. Then craft 8 planks around the full bucket.",
                "Lots of parts need this wood.",
            ],
            tasks=[item(IE + "treated_wood_horizontal", 16)], rewards=[xp(150)],
        ),
        Quest(
            slug="steel", title="Simple Steel", icon="mekanism:ingot_steel", x=3.0, y=1.0,
            description=[
                "Build the Crude Blast Furnace the same way: 27 Blast Bricks in a 3x3x3 cube, then the hammer.",
                "Iron goes in with Coal Coke or charcoal as fuel, and steel comes out. Clear out the slag or it stops. It's the same steel Mekanism makes, so you can use it for both.",
            ],
            tasks=[observe(IE + "blast_furnace"), item("mekanism:ingot_steel", 8)], rewards=[give(IE + "coal_coke", 16), xp(150)],
        ),
        Quest(
            slug="windmill", title="Wind Power", icon=IE + "windmill", x=4.5, y=-1.0,
            description=["Put a Windmill on a Kinetic Dynamo, up high with open space around it, and it makes power for free."],
            tasks=[observe(IE + "windmill"), observe(IE + "dynamo")], rewards=[xp(200)],
        ),
        Quest(
            slug="wires", title="Hanging Wires", icon=IE + "wirecoil_copper", x=6.0, y=-1.0,
            description=[
                "Power here travels through real wires. Put a connector on each machine, then use a wire coil on one connector and then the other.",
                "Don't touch a bare wire while it's carrying power. It hurts.",
            ],
            tasks=[item(IE + "connector_lv", 2), item(IE + "wirecoil_copper", 4)], rewards=[give(IE + "wirecoil_copper", 4)],
        ),
        Quest(
            slug="metal_press", title="Under Pressure", icon=IE + "metal_press", x=4.5, y=1.0,
            description=["The Metal Press stamps ingots into plates, rods and wires. The manual has its layout. Make it a mold at an Engineer's Workbench."],
            tasks=[observe(IE + "metal_press")], rewards=[xp(250)],
        ),
        Quest(
            slug="crusher", title="Mind Your Fingers", icon=IE + "crusher", x=6.0, y=1.0,
            description=["The Crusher grinds ore into dust, so you get more metal from each one. It grinds anything else that falls in too, including you."],
            tasks=[observe(IE + "crusher")], rewards=[xp(300)],
        ),
        Quest(
            slug="arc_furnace", title="Heavy Industry", icon=IE + "arc_furnace", x=8.0, y=0.0,
            shape="gear", size=1.5,
            description=["The Arc Furnace is the giant of the workshop. It smelts whole batches at once, with lightning. Build one and look at it."],
            tasks=[observe(IE + "arc_furnace")], rewards=[give("minecraft:diamond", 4), xp(500)],
        ),
    ],
)
