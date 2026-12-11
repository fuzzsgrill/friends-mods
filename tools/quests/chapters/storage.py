from model import Chapter, Quest, give, item, observe, xp

RS = "refinedstorage:"
SB = "sophisticatedbackpacks:"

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
    ],
)
