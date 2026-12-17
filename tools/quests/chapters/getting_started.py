from model import Chapter, Quest, checkmark, give, item, observe, observe_tag, xp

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
                "Your backpack fits the back slot, which frees up your chest slot for armour. If you die, it goes back there when you open your grave.",
            ],
            tasks=[checkmark()], rewards=[xp(50)],
        ),
        Quest(
            slug="insurance", title="Insurance", icon="minecraft:skeleton_skull", x=1.5, y=1.5,
            description=[
                "If you die, your gear goes into a grave where you fell, and you get an Obituary item with the coordinates. Type /back to go to your newest grave, then open it to get everything back.",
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
                "Crops and saplings grow faster if you stand next to them and crouch up and down quickly. Yes, really: twerk your farm along. It doesn't work on Inferium crops.",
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
        # Easy early materials.
        Quest(
            slug="crook", title="By Hook", icon="ftbstuff:stone_crook", x=0.0, y=3.5,
            description=[
                "Break leaves or short grass with a Stone Crook for extra string, and oak saplings or apples from leaves and seeds from grass.",
                "String makes the mesh for your first sluice.",
            ],
            tasks=[item("ftbstuff:stone_crook")], rewards=[give("minecraft:string", 4)],
        ),
        Quest(
            slug="hammer", title="Smash It", icon="ftbstuff:stone_hammer", x=1.5, y=3.5,
            description=["A hammer crushes blocks one step down: cobblestone to gravel, gravel to sand, sand to dust. All three go in a sluice."],
            tasks=[item("ftbstuff:stone_hammer"), item("ftbstuff:dust", 8)], rewards=[xp(50)],
        ),
        Quest(
            slug="sluice", title="Sluice", icon="ftbstuff:oak_sluice", x=3.0, y=3.5,
            description=[
                "A sluice washes ores out of gravel, sand and dust, so you can get metals without mining. Put in a mesh and water, then the blocks.",
                "Gravel gives coal, copper, iron and zinc. Sand gives redstone, gold, tin, osmium and lead. Dust gives lapis and quartz, and diamonds with a Gold Mesh or better.",
                "Any wood works, but this quest checks the oak one.",
            ],
            tasks=[item("ftbstuff:oak_sluice"), item("ftbstuff:cloth_mesh")], rewards=[give("minecraft:gravel", 32)],
        ),
        Quest(
            slug="cobble_generator", title="Endless Cobble", icon="ftbstuff:stone_cobblestone_generator", x=4.5, y=3.5,
            description=[
                "A Stone Cobble Generator makes about one cobblestone a second, with no power. Put a chest on top and it fills it.",
                "Iron, gold, diamond and netherite ones are much faster. Hammer the cobblestone and you never run out of things to sluice.",
            ],
            tasks=[item("ftbstuff:stone_cobblestone_generator")], rewards=[xp(100)],
        ),
        Quest(
            slug="bonsai", title="Bonsai", icon="bonsaitrees4:bonsaipot", x=6.0, y=3.5,
            description=[
                "Grow trees in a pot. Right-click a Bonsai Pot with dirt, then a sapling, then open it and put an axe in the tool slot.",
                "Put a hopper underneath to collect the wood. No axe, no harvest: the tree just stands there.",
            ],
            tasks=[item("bonsaitrees4:bonsaipot"), observe("bonsaitrees4:bonsaipot")], rewards=[give("minecraft:oak_sapling", 2)],
        ),
        Quest(
            slug="pocket_crafting", title="Pocket Crafting", icon="crafting_on_a_stick:crafting_table", x=7.5, y=3.5,
            description=[
                "Put a crafting table on a stick and craft anywhere. Use it in your hand, or put it in its Curios slot and press V.",
                "Anvils, stonecutters and other workbenches go on a stick too.",
            ],
            tasks=[item("crafting_on_a_stick:crafting_table")], rewards=[xp(50)],
        ),
        Quest(
            slug="mega_torch", title="No Monsters Allowed", icon="torchmaster:megatorch", x=9.0, y=3.5,
            description=[
                "A Mega Torch stops hostile mobs from spawning within 64 blocks in every direction. Put one in the middle of your base.",
                "It doesn't remove mobs that are already there, and mob spawners still work. It blocks grizzly bears too, so keep it away from bear country.",
            ],
            tasks=[item("torchmaster:megatorch"), observe("torchmaster:megatorch")], rewards=[xp(150)],
        ),
        Quest(
            slug="botany_pot", title="Pot Luck", icon="botanypots:terracotta_hopper_botany_pot", x=10.5, y=3.5,
            description=[
                "A Botany Pot grows a crop in one block. Put in soil, then a seed.",
                "Add a hopper to make a Hopper Botany Pot, which harvests itself and drops into a chest or hopper below. Any colour works, but this quest checks the plain one.",
            ],
            tasks=[item("botanypots:terracotta_hopper_botany_pot"), observe("botanypots:terracotta_hopper_botany_pot")], rewards=[give("minecraft:bone_meal", 8)],
        ),
    ],
)
