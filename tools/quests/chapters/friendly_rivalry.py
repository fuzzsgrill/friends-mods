"""Challenge track: standalone group goals. No locks, no order; rewards are for show."""
from model import Chapter, Quest, advancement, biome, give, item, observe, xp

BWG = "biomeswevegone:"

CHAPTER = Chapter(
    slug="friendly_rivalry", title="Friendly Rivalry", group="challenge", icon="minecraft:firework_rocket", order=0,
    quests=[
        # Row 1: warm-ups, an evening or two each.
        Quest(
            slug="potluck", title="Potluck", icon="minecraft:cake", x=0.0, y=0.0,
            description=[
                "Everything in this chapter is optional and open from day one, in any order. They're big goals made for a group: split the work and race other crews. Rewards are just for show.",
                "First up, a potluck. Cook something from every corner of the world, both kinds of duck included, and bring a cake.",
            ],
            tasks=[item("duckling:cooked_duck"), item("naturalist:cooked_duck"), item("naturalist:cooked_venison"),
                   item("naturalist:cooked_crab_meat"), item("naturalist:cooked_bass"), item("duckling:holiday_fruit_cake"),
                   item("minecraft:cake")],
            rewards=[give("naturalist:plush_bear"), xp(200)],
        ),
        Quest(
            slug="dance_party", title="Dance Party", icon="minecraft:jukebox", x=1.5, y=0.0,
            description=["Throw a party: a jukebox and both of Naturalist's music discs. Twerking encouraged."],
            tasks=[item("minecraft:jukebox"), item("naturalist:music_disc_wild_ones"), item("naturalist:music_disc_death_by_hogs")],
            rewards=[give("minecraft:firework_rocket", 16), xp(200)],
        ),
        Quest(
            slug="waystone_web", title="Waystone Web", icon="waystones:waystone", x=3.0, y=0.0,
            description=["Build a waystone network: eight waystones, one at each base, farm and point of interest your crew cares about."],
            tasks=[item("waystones:waystone", 8)],
            rewards=[give("minecraft:goat_horn"), xp(200)],
        ),
        Quest(
            slug="million_furnace", title="A Million Furnace", icon="ironfurnaces:million_furnace", x=4.5, y=0.0,
            description=["Iron Furnaces' Million Furnace. Pool every furnace upgrade you've got."],
            tasks=[item("ironfurnaces:million_furnace")],
            rewards=[give("minecraft:firework_rocket", 16), xp(300)],
        ),
        Quest(
            slug="biome_hunters", title="Biome Hunters", icon="minecraft:compass", x=6.0, y=0.0,
            description=["Twelve of Oh The Biomes We've Gone's rarer biomes. Split the map and race each other."],
            tasks=[biome(BWG + b) for b in ("crag_gardens", "dead_sea", "enchanted_tangle", "ironwood_gour", "pale_bog",
                                            "red_rock_peaks", "skyris_vale", "weeping_witch_forest", "white_mangrove_marshes",
                                            "cika_woods", "araucaria_savanna", "firecracker_chaparral")],
            rewards=[give("minecraft:firework_rocket", 16), xp(500)],
        ),
        # Row 2: big builds.
        Quest(
            slug="rail_link", title="Rail Link", icon="create:track_station", x=0.0, y=2.0,
            description=["Link everyone's bases by train: 256 track and a station in front of you. Bonus points for Create: Interiors seats."],
            tasks=[item("create:track", 256), observe("create:track_station")],
            rewards=[give("minecraft:firework_rocket", 32), xp(500)],
        ),
        Quest(
            slug="one_network", title="One Network", icon="rsinfinitybooster:dimension_card", x=1.5, y=2.0,
            description=["One Refined Storage network for the whole crew, reachable from any dimension: a Dimension Card and a Wireless Transmitter to put it in."],
            tasks=[item("rsinfinitybooster:dimension_card"), observe("refinedstorage:wireless_transmitter")],
            rewards=[give("minecraft:firework_rocket", 32), xp(500)],
        ),
        Quest(
            slug="drone_squadron", title="Drone Squadron", icon="pneumaticcraft:drone", x=3.0, y=2.0,
            description=["Four PneumaticCraft drones. Give them jobs."],
            tasks=[item("pneumaticcraft:drone", 4)],
            rewards=[give("minecraft:firework_rocket", 32), xp(500)],
        ),
        Quest(
            slug="full_beacon", title="Full Beacon", icon="minecraft:beacon", x=4.5, y=2.0,
            description=["A full four-layer beacon pyramid. Mine it, mill it, or automate it."],
            tasks=[advancement("minecraft:nether/create_full_beacon")],
            rewards=[give("minecraft:firework_rocket", 32), xp(500)],
        ),
        Quest(
            slug="netherite_bag", title="Netherite Bag", icon="sophisticatedbackpacks:netherite_backpack", x=6.0, y=2.0,
            description=["The top backpack tier."],
            tasks=[item("sophisticatedbackpacks:netherite_backpack")],
            rewards=[give("minecraft:firework_rocket", 32), xp(500)],
        ),
        # Row 3: legends.
        Quest(
            slug="dragon", title="Here Be Dragons", icon="minecraft:dragon_head", x=0.0, y=4.0,
            shape="gear", size=1.5,
            description=["Go to the End together and kill the Ender Dragon."],
            tasks=[advancement("minecraft:end/kill_dragon")],
            rewards=[give("minecraft:dragon_head"), xp(1000)],
        ),
        Quest(
            slug="nitro_reactor", title="Nitro Reactor", icon="powah:reactor_nitro", x=1.75, y=4.0,
            shape="gear", size=1.5,
            description=["A full Nitro-tier Powah reactor: all 36 blocks."],
            tasks=[item("powah:reactor_nitro", 36)],
            rewards=[give("naturalist:plush_bear"), xp(1000)],
        ),
        Quest(
            slug="star_power", title="Star Power", icon="mekanismgenerators:fusion_reactor_controller", x=3.5, y=4.0,
            shape="gear", size=1.5,
            description=["A built Fusion Reactor. Look at its controller."],
            tasks=[observe("mekanismgenerators:fusion_reactor_controller")],
            rewards=[give("naturalist:plush_bear"), xp(1000)],
        ),
        Quest(
            slug="antimatter", title="Antimatter", icon="mekanism:pellet_antimatter", x=5.25, y=4.0,
            shape="gear", size=1.5,
            description=["Mekanism's hardest material: one antimatter pellet from a Supercritical Phase Shifter, fed polonium."],
            tasks=[item("mekanism:pellet_antimatter")],
            rewards=[give("naturalist:plush_bear"), xp(1000)],
        ),
        Quest(
            slug="mekasuit", title="Iron Friend", icon="mekanism:mekasuit_helmet", x=7.0, y=4.0,
            shape="gear", size=1.5,
            description=["A full MekaSuit."],
            tasks=[item("mekanism:mekasuit_helmet"), item("mekanism:mekasuit_bodyarmor"), item("mekanism:mekasuit_pants"),
                   item("mekanism:mekasuit_boots")],
            rewards=[give("naturalist:plush_bear"), xp(1000)],
        ),
        Quest(
            slug="adventuring_time", title="Adventuring Time", icon="minecraft:diamond_boots", x=3.5, y=5.75,
            shape="gear", size=1.5,
            description=["The long one: Minecraft's own Adventuring Time advancement, every vanilla Overworld biome. Each player earns this one alone."],
            tasks=[advancement("minecraft:adventure/adventuring_time")],
            rewards=[give("minecraft:elytra"), xp(1500)],
        ),
        # Newer mods, one at the end of each row.
        Quest(
            slug="hibernation_club", title="Hibernation Club", icon="bear_necessities:bear_armor_chestplate", x=7.5, y=0.0,
            description=["Bear onesies for the whole crew: four full sets. Group photo required."],
            tasks=[item("bear_necessities:bear_armor_" + part, 4) for part in ("helmet", "chestplate", "leggings", "boots")],
            rewards=[give("naturalist:plush_bear"), xp(200)],
        ),
        Quest(
            slug="diamond_garden", title="Diamond Garden", icon="mysticalagriculture:diamond_seeds", x=7.5, y=2.0,
            description=["Grow your diamonds: eight diamond seeds and a planted crop to look at."],
            tasks=[item("mysticalagriculture:diamond_seeds", 8), observe("mysticalagriculture:diamond_crop")],
            rewards=[give("minecraft:firework_rocket", 32), xp(500)],
        ),
        Quest(
            slug="paradox", title="Paradox", icon="justdirethings:paradoxmachine", x=8.75, y=4.0,
            shape="gear", size=1.5,
            description=["The Paradox Machine, the end of the road in Just Dire Things. It takes Eclipse Alloy, Time Crystals and a bucket of Time Fluid."],
            tasks=[item("justdirethings:paradoxmachine")],
            rewards=[give("naturalist:plush_bear"), xp(1000)],
        ),
        Quest(
            slug="data_center", title="Data Center", icon="hostilenetworks:data_center", x=10.5, y=4.0,
            shape="gear", size=1.5,
            description=["The biggest machine in Hostile Neural Networks: a 7x7x7 room that runs up to 25 models at once. They all have to be Self Aware. Look at yours."],
            tasks=[observe("hostilenetworks:data_center")],
            rewards=[give("naturalist:plush_bear"), xp(1000)],
        ),
    ],
)
