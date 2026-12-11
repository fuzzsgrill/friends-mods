from model import Chapter, Quest, checkmark, give, item, observe_tag, xp

CHAPTER = Chapter(
    slug="getting_started", title="Getting Started", group="start_here",
    icon="sophisticatedbackpacks:backpack", order=1,
    quests=[
        Quest(
            slug="faster_heat", title="Faster Heat", icon="ironfurnaces:iron_furnace", x=0.0, y=0.0,
            description=[
                "Vanilla furnaces are slow. An Iron Furnace smelts faster, and later you can upgrade it in place to even faster tiers without emptying it.",
            ],
            tasks=[item("ironfurnaces:iron_furnace")], rewards=[give("minecraft:coal", 16)],
        ),
        Quest(
            slug="pack_your_bag", title="Pack Your Bag", icon="sophisticatedbackpacks:backpack", x=1.5, y=-1.5,
            description=[
                "A Sophisticated Backpack is extra inventory you carry. Upgrades turn it into a magnet, an auto-pickup filter, a portable crafting table and more.",
            ],
            tasks=[item("sophisticatedbackpacks:backpack")], rewards=[give("sophisticatedbackpacks:upgrade_base")],
        ),
        Quest(
            slug="wear_it", title="Wear It", icon="minecraft:leather_chestplate", x=3.0, y=-1.5,
            description=[
                "Curios adds accessory slots (back, belt, rings, charms and more). Open them with the Curios button in your inventory.",
                "Your backpack fits the back slot, which frees up your chest slot for armour.",
            ],
            tasks=[checkmark()], rewards=[xp(50)],
        ),
        Quest(
            slug="insurance", title="Insurance", icon="minecraft:skeleton_skull", x=1.5, y=1.5,
            description=[
                "If you die, your gear goes into a grave where you fell, and you get an Obituary item with the coordinates. Go back and open the grave to get it all back.",
            ],
            tasks=[checkmark()], rewards=[xp(50)],
        ),
        Quest(
            slug="camp_out", title="Camp Out", icon="comforts:sleeping_bag_white", x=3.0, y=1.5,
            description=[
                "Away from home? A Sleeping Bag lets you skip the night without moving your spawn point. Place one (any colour) and look at it.",
            ],
            tasks=[observe_tag("comforts:sleeping_bags")], rewards=[xp(50)],
        ),
        Quest(
            slug="timber", title="Timber", icon="dynamictrees:oak_seed", x=4.5, y=-1.5,
            description=[
                "Trees here are Dynamic Trees: they grow branch by branch, and cutting the trunk brings the whole tree down.",
                "Fallen trees drop seeds. Plant one to grow a new tree.",
            ],
            tasks=[item("dynamictrees:oak_seed")], rewards=[give("minecraft:bone_meal", 16)],
        ),
        Quest(
            slug="shake_it", title="Shake It", icon="minecraft:wheat_seeds", x=4.5, y=0.0,
            description=[
                "Crops and saplings grow faster if you stand next to them and crouch up and down quickly. Yes, really: twerk your farm along.",
            ],
            tasks=[checkmark()], rewards=[xp(50)],
        ),
        Quest(
            slug="take_out_the_trash", title="Take Out the Trash", icon="trashcans:item_trash_can", x=4.5, y=1.5,
            description=[
                "An Item Trash Can deletes whatever goes in it. Pipe junk into it, or use its filter to delete only what you don't want.",
            ],
            tasks=[item("trashcans:item_trash_can")], rewards=[xp(50)],
        ),
        Quest(
            slug="first_spin", title="First Spin", icon="create:water_wheel", x=6.0, y=-0.75,
            description=[
                "Create machines run on rotation. Put a Water Wheel in flowing water and carry its rotation along Shafts to a machine.",
                "The Create department goes much further.",
            ],
            tasks=[item("create:water_wheel"), item("create:shaft", 4)], rewards=[give("create:andesite_alloy", 8)],
        ),
        Quest(
            slug="first_power", title="First Power", icon="powah:furnator_starter", x=6.0, y=0.75,
            description=[
                "Most tech mods run on FE (energy). A Furnator burns fuel into FE, and an Energy Cell stores it so your machines don't stall.",
            ],
            tasks=[item("powah:furnator_starter"), item("powah:energy_cell_starter")], rewards=[xp(100)],
        ),
    ],
)
