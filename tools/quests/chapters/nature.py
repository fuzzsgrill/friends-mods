from model import Chapter, Quest, biome, give, item, xp

BWG = "biomeswevegone:"
YCB = "yungscavebiomes:"

CHAPTER = Chapter(
    slug="nature", title="Nature & Exploration", group="departments", icon="minecraft:filled_map", order=6,
    quests=[
        Quest(
            slug="new_world", title="A Bigger World", icon="minecraft:filled_map", x=0.0, y=0.0,
            description=[
                "Oh The Biomes We've Gone adds over 50 new biomes, YUNG's mods rebuild the caves, and Trek adds new structures to find. Pack a bag and go.",
                "Start with a Sakura Grove: pink trees, hard to miss.",
            ],
            tasks=[biome(BWG + "sakura_grove")], rewards=[xp(100)],
        ),
        Quest(
            slug="redwoods", title="Tall Trees", icon="minecraft:spruce_sapling", x=1.5, y=-1.5,
            description=["Find a Redwood Thicket, with some of the biggest trees in the game."],
            tasks=[biome(BWG + "redwood_thicket")], rewards=[xp(100)],
        ),
        Quest(
            slug="rainbow_beach", title="Rainbow Beach", icon="minecraft:sand", x=1.5, y=1.5,
            description=["Find a Rainbow Beach, a shore covered in colourful plants."],
            tasks=[biome(BWG + "rainbow_beach")], rewards=[xp(100)],
        ),
        Quest(
            slug="branch_out", title="Branch Out", icon="dynamictrees:spruce_seed", x=3.0, y=-1.5,
            description=["Dynamic Trees drop seeds for their own kind. Collect seeds from four different trees and start a tree farm."],
            tasks=[item("dynamictrees:oak_seed"), item("dynamictrees:birch_seed"), item("dynamictrees:spruce_seed"), item("dynamictrees:jungle_seed")],
            rewards=[give("minecraft:bone_meal", 32)],
        ),
        Quest(
            slug="duck_duck", title="Duck, Duck", icon="duckling:duck_egg", x=3.0, y=0.0,
            description=["This pack has two kinds of duck, from Duckling and from Naturalist. Find both and bring back an egg from each."],
            tasks=[item("duckling:duck_egg"), item("naturalist:duck_egg")], rewards=[xp(150)],
        ),
        Quest(
            slug="bug_catcher", title="Bug Catcher", icon="naturalist:capture_net", x=3.0, y=1.5,
            description=["Naturalist adds wildlife all over the world. Make a Capture Net and catch a butterfly with it."],
            tasks=[item("naturalist:capture_net"), item("naturalist:butterfly")], rewards=[xp(100)],
        ),
        Quest(
            slug="lost_caves", title="Lost Caves", icon=YCB + "ancient_sand", x=4.5, y=-1.5,
            description=["Deep underground, YUNG's Cave Biomes adds the Lost Caves: sandstone caverns with their own plants and creatures. Find them and bring back a prickly peach."],
            tasks=[biome(YCB + "lost_caves"), item(YCB + "prickly_peach")], rewards=[xp(200)],
        ),
        Quest(
            slug="frosted_caves", title="Frosted Caves", icon=YCB + "ice_sheet", x=4.5, y=1.5,
            description=["The Frosted Caves are icy caverns underground. Find them and bring back a frost lily."],
            tasks=[biome(YCB + "frosted_caves"), item(YCB + "frost_lily")], rewards=[xp(200)],
        ),
        Quest(
            slug="world_tour", title="World Tour", icon="minecraft:compass", x=6.5, y=0.0,
            shape="gear", size=1.5,
            description=["Visit six biomes spread across the world: snow, desert, jungle, swamp, peaks and forest. Waystones along the way make the trip home easier."],
            tasks=[biome(BWG + "shattered_glacier"), biome(BWG + "mojave_desert"), biome(BWG + "jacaranda_jungle"),
                   biome(BWG + "bayou"), biome(BWG + "howling_peaks"), biome(BWG + "black_forest")],
            rewards=[give("minecraft:diamond", 4), xp(500)],
        ),
    ],
)
