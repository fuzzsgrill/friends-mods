from model import Chapter, Quest, give, item, xp

CHAPTER = Chapter(
    slug="building", title="Building", group="departments", icon="mcwfurnitures:oak_chair", order=5,
    quests=[
        Quest(
            slug="front_door", title="Front Door", icon="mcwdoors:oak_barn_door", x=0.0, y=0.0,
            description=[
                "Macaw's mods add hundreds of building blocks in every wood and stone: doors, windows, roofs, furniture, bridges and paths.",
                "Browse them in JEI by typing the mod name (for example @macaw). Start with a better front door.",
            ],
            tasks=[item("mcwdoors:oak_barn_door")], rewards=[xp(50)],
        ),
        Quest(
            slug="windows", title="Let the Light In", icon="mcwwindows:oak_window", x=1.5, y=-1.5,
            description=["Macaw's Windows come with frames, shutters and curtains."],
            tasks=[item("mcwwindows:oak_window", 4)], rewards=[xp(50)],
        ),
        Quest(
            slug="roof", title="Raise the Roof", icon="mcwroofs:oak_roof", x=1.5, y=0.0,
            description=["Macaw's Roofs have steep, lower, attic and top pieces, so a roof can have a real pitch."],
            tasks=[item("mcwroofs:oak_roof", 16), item("mcwroofs:oak_top_roof", 4)], rewards=[xp(50)],
        ),
        Quest(
            slug="furnish", title="Furnish It", icon="mcwfurnitures:oak_table", x=3.0, y=-1.5,
            description=["Macaw's Furniture: chairs you can sit on, tables, desks and more."],
            tasks=[item("mcwfurnitures:oak_chair", 2), item("mcwfurnitures:oak_table")], rewards=[xp(50)],
        ),
        Quest(
            slug="kitchen", title="Kitchen", icon="mcwfurnitures:oak_kitchen_cabinet", x=3.0, y=0.0,
            description=["Kitchen cabinets, counters and wardrobes are real storage: open them like chests."],
            tasks=[item("mcwfurnitures:oak_kitchen_cabinet", 2), item("mcwfurnitures:oak_wardrobe")], rewards=[xp(50)],
        ),
        Quest(
            slug="bridge", title="Mind the Gap", icon="mcwbridges:rope_oak_bridge", x=1.5, y=1.5,
            description=["Macaw's Bridges: rope bridges, log bridges and stone ones. They connect neatly when you place them in a line."],
            tasks=[item("mcwbridges:rope_oak_bridge", 8)], rewards=[xp(50)],
        ),
        Quest(
            slug="paths", title="Paths", icon="mcwpaths:andesite_running_bond_path", x=3.0, y=1.5,
            description=["Macaw's Paths turn stone into paving patterns, with slabs and stairs to match."],
            tasks=[item("mcwpaths:andesite_running_bond_path", 16)], rewards=[xp(50)],
        ),
        Quest(
            slug="take_a_seat", title="Take a Seat", icon="interiors:red_chair", x=4.5, y=1.5,
            description=["Create: Interiors adds chairs and cushions you can sit on, and they keep working on moving Create contraptions. Give your train real seats."],
            tasks=[item("interiors:red_chair", 2)], rewards=[xp(100)],
        ),
        Quest(
            slug="open_house", title="Open House", icon="mcwroofs:oak_steep_roof", x=6.0, y=0.0,
            shape="gear", size=1.5,
            description=["A finished home: bring a door, windows, a roof with its top, furniture, a kitchen, a bridge to the door and a path to it. Then invite your friends over."],
            tasks=[item("mcwdoors:oak_cottage_door"), item("mcwwindows:oak_window2", 6), item("mcwroofs:oak_steep_roof", 24),
                   item("mcwfurnitures:oak_bookshelf"), item("mcwfurnitures:oak_counter", 2),
                   item("mcwbridges:oak_log_bridge_middle", 4), item("mcwpaths:andesite_flagstone_path", 16)],
            rewards=[give("minecraft:diamond", 2), xp(300)],
        ),
        Quest(
            slug="elevator", title="Going Up?", icon="elevatorid:elevator_white", x=4.5, y=-1.5,
            description=[
                "Put two Elevators of the same colour straight above each other. Jump to go up a floor, sneak to go down.",
                "Any colour works, but this quest checks white ones. Dye them after.",
            ],
            tasks=[item("elevatorid:elevator_white", 2)], rewards=[xp(100)],
        ),
        Quest(
            slug="chipped_stone", title="Chip Away", icon="chipped:mason_table", x=1.5, y=3.0,
            description=["Chipped adds thousands of looks for ordinary blocks. Put stone, cobblestone or deepslate in a Mason Table and pick the one you like."],
            tasks=[item("chipped:mason_table")], rewards=[give("minecraft:stone", 64)],
        ),
        Quest(
            slug="chipped_wood", title="Knock on Wood", icon="chipped:carpenters_table", x=3.0, y=3.0,
            description=["The Carpenters Table does the same for wood. Glass, wool, plants, metal blocks and lanterns have benches of their own."],
            tasks=[item("chipped:carpenters_table")], rewards=[give("minecraft:oak_planks", 64)],
        ),
        Quest(
            slug="chipped_tools", title="Pocket Chisel", icon="chipped:chisel", x=4.5, y=3.0,
            description=["Combine a Mason Table with an iron ingot and you get a Chisel: the same bench, carried in your hand."],
            tasks=[item("chipped:chisel")], rewards=[xp(100)],
        ),
    ],
)
