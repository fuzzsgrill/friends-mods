from model import Chapter, Quest, give, item, observe, xp

RS = "refinedstorage:"
MR = "modularrouters:"
SB = "sophisticatedbackpacks:"
FS = "functionalstorage:"

CHAPTER = Chapter(
    slug="storage", title="Storage & Logistics", group="departments", icon=RS + "controller", order=3,
    quests=[
        Quest(
            slug="processors", title="Processors", icon=RS + "basic_processor", x=0.0, y=0.0,
            description=[
                "Refined Storage puts all your items in one searchable network instead of a wall of chests.",
                "Its parts start with processors (cook the raw ones) and quartz-enriched iron.",
            ],
            tasks=[item(RS + "basic_processor", 4), item(RS + "quartz_enriched_iron", 8)], rewards=[xp(100)],
        ),
        Quest(
            slug="network", title="The Network", icon=RS + "controller", x=1.5, y=0.0,
            description=[
                "A Controller runs the network on FE. Cables connect a Disk Drive for storage and a Grid to use it.",
                "Quests check the undyed blocks; dye them after.",
            ],
            tasks=[item(RS + "controller"), item(RS + "disk_drive"), item(RS + "grid"), item(RS + "cable", 16)],
            rewards=[xp(150)],
        ),
        Quest(
            slug="disks", title="Disks", icon=RS + "4k_storage_part", x=3.0, y=-1.5,
            description=["Storage parts go into disks. Step up from 1k to 4k and 16k."],
            tasks=[item(RS + "4k_storage_part", 2), item(RS + "16k_storage_part")], rewards=[xp(150)],
        ),
        Quest(
            slug="io", title="In and Out", icon=RS + "importer", x=3.0, y=0.0,
            description=["Importers pull items into the network from a chest or machine; Exporters push them out."],
            tasks=[item(RS + "importer"), item(RS + "exporter")], rewards=[xp(100)],
        ),
        Quest(
            slug="patterns", title="Patterns", icon=RS + "pattern_grid", x=3.0, y=1.5,
            description=["Autocrafting: write a recipe onto a Pattern in the Pattern Grid and put it in an Autocrafter."],
            tasks=[item(RS + "pattern_grid"), item(RS + "autocrafter"), item(RS + "pattern", 8)], rewards=[xp(200)],
        ),
        Quest(
            slug="wireless", title="Wireless", icon=RS + "wireless_grid", x=4.5, y=0.0,
            description=["A Wireless Transmitter on the network and a Wireless Grid in your hand reach your storage from anywhere in range. Range Upgrades extend it."],
            tasks=[item(RS + "wireless_transmitter"), item(RS + "wireless_grid"), item(RS + "range_upgrade")], rewards=[xp(150)],
        ),
        Quest(
            slug="infinity", title="Infinite Range", icon="rsinfinitybooster:infinity_card", x=6.0, y=0.0,
            description=["The Infinity Card from RS Infinity Booster goes in a Wireless Transmitter: unlimited range in that dimension. The Dimension Card reaches across dimensions too."],
            tasks=[item("rsinfinitybooster:infinity_card")], rewards=[xp(200)],
        ),
        Quest(
            slug="bigger_bag", title="Bigger Bag", icon=SB + "iron_backpack", x=0.0, y=2.5,
            description=["Backpacks upgrade in place, contents and all: craft one into the next tier. Iron is the first big jump."],
            tasks=[item(SB + "iron_backpack")], rewards=[xp(100)],
        ),
        Quest(
            slug="bag_upgrades", title="Smart Bag", icon=SB + "magnet_upgrade", x=1.5, y=2.5,
            description=["A Magnet Upgrade pulls drops into the bag; a Pickup Upgrade filters what it keeps."],
            tasks=[item(SB + "magnet_upgrade"), item(SB + "pickup_upgrade")], rewards=[xp(100)],
        ),
        Quest(
            slug="diamond_bag", title="Diamond Bag", icon=SB + "diamond_backpack", x=3.0, y=2.5,
            description=["Diamond backpacks have room for a lot more, and more upgrade slots."],
            tasks=[item(SB + "diamond_backpack")], rewards=[xp(150)],
        ),
        Quest(
            slug="autocrafting", title="Autocrafting", icon=RS + "autocrafter", x=7.5, y=1.5,
            shape="gear", size=1.5,
            description=["A network that crafts for you: look at your Controller and an Autocrafter on it, and bring an Autocrafting Monitor to watch the jobs."],
            tasks=[observe(RS + "controller"), observe(RS + "autocrafter"), item(RS + "autocrafting_monitor")],
            rewards=[give("minecraft:diamond", 4), xp(500)],
        ),
        Quest(
            slug="big_disk", title="Big Disk", icon=RS + "64k_storage_part", x=7.5, y=-1.5,
            shape="gear", size=1.5,
            description=["Top-tier item storage: a 64k storage disk."],
            tasks=[item(RS + "64k_storage_disk")], rewards=[give("minecraft:diamond", 4), xp(500)],
        ),
        # Drawers.
        Quest(
            slug="drawer", title="First Drawer", icon=FS + "oak_1", x=0.0, y=4.5,
            description=[
                "A drawer holds a lot of one kind of item and shows it on the front. Great for cobblestone, seeds and sluice output.",
                "There are drawers for 2 and 4 kinds too. Every wood has its own, but quests check the oak ones.",
            ],
            tasks=[item(FS + "oak_1")], rewards=[xp(50)],
        ),
        Quest(
            slug="drawer_upgrades", title="More Room", icon=FS + "gold_upgrade", x=1.5, y=4.5, depends=["drawer"],
            description=[
                "Upgrades go inside a drawer. Copper, Gold, Diamond and Netherite each make it hold more.",
                "Careful with the Void Upgrade: it destroys whatever doesn't fit.",
            ],
            tasks=[item(FS + "copper_upgrade"), item(FS + "gold_upgrade")], rewards=[xp(100)],
        ),
        Quest(
            slug="compacting_drawer", title="Squash It", icon=FS + "compacting_drawer", x=3.0, y=4.5, depends=["drawer"],
            description=["A Compacting Drawer turns nuggets, ingots and blocks into each other for you. Put in one kind and take out another."],
            tasks=[item(FS + "compacting_drawer")], rewards=[xp(100)],
        ),
        Quest(
            slug="drawer_wall", title="Drawer Wall", icon=FS + "storage_controller", x=4.5, y=4.5, depends=["drawer"],
            description=[
                "One block for a whole wall of drawers. Place a Storage Controller and connect nearby drawers to it with the Linking Tool.",
                "Bring 16 four-slot oak drawers and the tool, then look at your controller.",
            ],
            tasks=[item(FS + "oak_4", 16), item(FS + "linking_tool"), observe(FS + "storage_controller")],
            rewards=[xp(300)],
        ),
        Quest(
            slug="portable_grid", title="Pocket Storage", icon=RS + "portable_grid", x=4.5, y=1.5,
            description=[
                "A Portable Grid is a small storage system you carry. Put a storage disk in it and charge it.",
                "It fits in the Refined Storage slots in your Curios screen, and so does a Wireless Grid.",
            ],
            tasks=[item(RS + "portable_grid")], rewards=[xp(150)],
        ),
        Quest(
            slug="external_storage", title="Old-School Chests", icon=RS + "external_storage", x=0.0, y=6.5,
            description=[
                "Like opening chests? Keep them. Put an External Storage on a chest, barrel or drawer and connect it to the network with cable.",
                "The items stay in the real chest, so you can still open it, and the grid sees and uses them too. Look at your External Storage to finish.",
            ],
            tasks=[observe(RS + "external_storage")], rewards=[xp(150)],
        ),
        Quest(
            slug="iron_chests", title="Bigger Chests", icon="ironchest:diamond_chest", x=1.5, y=6.5,
            description=[
                "Iron Chests adds bigger chests: copper, iron, gold, diamond, crystal and obsidian.",
                "Upgrade items turn a chest you've already placed into the next size up, without emptying it.",
            ],
            tasks=[item("ironchest:iron_chest")], rewards=[xp(100)],
        ),
        Quest(
            slug="sophisticated_chest", title="Sophisticated Storage", icon="sophisticatedstorage:chest", x=3.0, y=6.5,
            description=[
                "Chests and barrels with a sort button and upgrade slots, like the backpacks.",
                "Tier upgrades make a placed one bigger, and upgrades like Magnet, Compacting and Smelting work just like in a backpack.",
            ],
            tasks=[item("sophisticatedstorage:chest"), item("sophisticatedstorage:upgrade_base")], rewards=[xp(150)],
        ),
        Quest(
            slug="modular_router", title="Modular Routers", icon=MR + "modular_router", x=0.0, y=8.5,
            description=[
                "A Modular Router is a small block that does whatever job its modules tell it to: move items, place or break blocks, suck up drops and more.",
                "Modules start as Blank Modules, made from paper, gold nuggets and redstone.",
            ],
            tasks=[item(MR + "modular_router"), item(MR + "blank_module", 4)], rewards=[xp(100)],
        ),
        Quest(
            slug="router_moving", title="Pull and Send", icon=MR + "sender_module_1", x=1.5, y=8.5,
            description=[
                "A Puller Module takes items out of the container next to the router. A Sender Module pushes them into a container a few blocks away.",
                "Put both in one router and you've got a pipe with no pipes. Each module's menu sets the direction and a filter.",
            ],
            tasks=[item(MR + "puller_module_1"), item(MR + "sender_module_1")], rewards=[xp(150)],
        ),
        Quest(
            slug="router_upgrades", title="Faster Routers", icon=MR + "speed_upgrade", x=3.0, y=8.5,
            description=["Upgrades go in the router's own upgrade slots. Speed Upgrades make it work more often, and Stack Upgrades move more items each time."],
            tasks=[item(MR + "speed_upgrade"), item(MR + "stack_upgrade")], rewards=[xp(150)],
        ),
        Quest(
            slug="router_blocks", title="Place and Break", icon=MR + "breaker_module", x=4.5, y=8.5,
            description=["A Placer Module places blocks from the router, and a Breaker Module breaks the block in front of it. Together they make a simple block farm, like a cobblestone generator that fills a chest."],
            tasks=[item(MR + "placer_module"), item(MR + "breaker_module")], rewards=[xp(200)],
        ),
    ],
)
