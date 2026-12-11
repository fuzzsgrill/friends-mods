from model import Chapter, Quest, give, item, xp

PC = "pneumaticcraft:"

CHAPTER = Chapter(
    slug="engineering", title="Engineering", group="departments", icon=PC + "drone", order=4,
    quests=[
        Quest(
            slug="compressor", title="Under Pressure", icon=PC + "air_compressor", x=0.0, y=0.0,
            description=[
                "PneumaticCraft runs on compressed air. An Air Compressor burns fuel to pressurize air, and Pressure Tubes carry it to machines.",
                "Watch the pressure: past a machine's limit, it explodes. A Manometer reads it.",
            ],
            tasks=[item(PC + "air_compressor"), item(PC + "pressure_tube", 8)], rewards=[xp(100)],
        ),
        Quest(
            slug="compressed_iron", title="Compressed Iron", icon=PC + "ingot_iron_compressed", x=1.5, y=-1.5,
            description=["Compressed iron is PneumaticCraft's basic metal. Blow up iron ingots with TNT for your first batch (some are lost), then press it properly in a Pressure Chamber."],
            tasks=[item(PC + "ingot_iron_compressed", 16)], rewards=[xp(100)],
        ),
        Quest(
            slug="pressure_chamber", title="Pressure Chamber", icon=PC + "pressure_chamber_valve", x=1.5, y=0.0,
            description=["The Pressure Chamber is a hollow multiblock of walls and glass, fed air through a valve. Items dropped inside are pressed into new ones. Iron becomes compressed iron at 2 bar."],
            tasks=[item(PC + "pressure_chamber_wall", 16), item(PC + "pressure_chamber_valve")], rewards=[xp(150)],
        ),
        Quest(
            slug="refinery", title="Black Gold", icon=PC + "refinery", x=3.0, y=-1.5,
            description=["Find an oil lake and pump it. A Refinery splits oil into lighter fuels like diesel and LPG, one fluid per output block stacked above it; more outputs give more kinds."],
            tasks=[item(PC + "refinery"), item(PC + "refinery_output", 2)], rewards=[xp(150)],
        ),
        Quest(
            slug="plastic", title="Plastic", icon=PC + "plastic", x=3.0, y=0.0,
            description=["Heat a Thermopneumatic Processing Plant above 100 °C and feed it LPG and coal to make molten plastic. Cool that with a Heat Frame to get plastic sheets."],
            tasks=[item(PC + "thermopneumatic_processing_plant"), item(PC + "plastic", 16)], rewards=[xp(150)],
        ),
        Quest(
            slug="assembly_line", title="Assembly Line", icon=PC + "assembly_controller", x=4.5, y=0.0,
            description=["The Assembly Line runs programs on whatever its platform holds. The laser program turns Empty PCBs (pressed in the Pressure Chamber) into Unassembled PCBs."],
            tasks=[item(PC + "assembly_controller"), item(PC + "assembly_platform"), item(PC + "assembly_laser"),
                   item(PC + "assembly_io_unit_import"), item(PC + "assembly_io_unit_export")],
            rewards=[xp(200)],
        ),
        Quest(
            slug="pcb", title="Circuit Boards", icon=PC + "printed_circuit_board", x=6.0, y=0.0,
            description=["Finish Unassembled PCBs with transistors and capacitors into Printed Circuit Boards. Drones and advanced machines need them. Make four."],
            tasks=[item(PC + "printed_circuit_board", 4)], rewards=[xp(200)],
        ),
        Quest(
            slug="programmer", title="Programmer", icon=PC + "programmer", x=6.0, y=1.5,
            description=["Drones do what the Programmer tells them. Programs are built from puzzle pieces: go here, dig this, drop it there."],
            tasks=[item(PC + "programmer")], rewards=[xp(150)],
        ),
        Quest(
            slug="elevator", title="Going Up", icon=PC + "elevator_base", x=1.5, y=1.5,
            description=["A pneumatic Elevator lifts you up its column of frames on compressed air."],
            tasks=[item(PC + "elevator_base"), item(PC + "elevator_frame", 8)], rewards=[xp(100)],
        ),
        Quest(
            slug="amadron", title="Amadron", icon=PC + "amadron_tablet", x=3.0, y=1.5,
            description=["The Amadron Tablet trades with an online shop. Drones pick up your payment and drop off your order."],
            tasks=[item(PC + "amadron_tablet")], rewards=[xp(150)],
        ),
        Quest(
            slug="drone", title="Drone", icon=PC + "drone", x=8.0, y=0.0,
            shape="gear", size=1.5,
            description=["Build a Drone: circuit boards, plastic and a pressure system all come together here. Program it and put it to work."],
            tasks=[item(PC + "drone")], rewards=[give("minecraft:diamond", 4), xp(500)],
        ),
        Quest(
            slug="pneumatic_armor", title="Suit Up", icon=PC + "pneumatic_helmet", x=8.0, y=1.75,
            shape="gear", size=1.5,
            description=["A full set of Pneumatic Armor, charged with air. Upgrades add jet boots, night vision, block tracking and more."],
            tasks=[item(PC + "pneumatic_helmet"), item(PC + "pneumatic_chestplate"), item(PC + "pneumatic_leggings"), item(PC + "pneumatic_boots")],
            rewards=[give("minecraft:diamond", 4), xp(500)],
        ),
    ],
)
