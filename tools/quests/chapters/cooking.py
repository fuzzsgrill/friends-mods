from model import Chapter, Quest, give, item, observe, xp

FD = "farmersdelight:"
CFB = "cookingforblockheads:"

CHAPTER = Chapter(
    slug="cooking", title="Kitchen", group="departments", icon=FD + "cooking_pot", order=11,
    quests=[
        Quest(
            slug="knife", title="Chop Chop", icon=FD + "flint_knife", x=0.0, y=0.0,
            description=[
                "Farmer's Delight is all about cooking. A knife and a Cutting Board are where it begins.",
                "Put food on the board and use the knife on it to cut it up. Killing animals with a knife gets you extra drops.",
            ],
            tasks=[item(FD + "flint_knife"), item(FD + "cutting_board")], rewards=[xp(50)],
        ),
        Quest(
            slug="cooking_pot", title="The Cooking Pot", icon=FD + "cooking_pot", x=1.5, y=0.0,
            description=[
                "The Cooking Pot makes meals from several ingredients at once. It needs heat underneath: a campfire, a Stove or a fire.",
                "Create: Central Kitchen lets Create's machines fill and run cooking pots too, once you want to automate it.",
            ],
            tasks=[item(FD + "cooking_pot")], rewards=[give("minecraft:bowl", 8)],
        ),
        Quest(
            slug="beef_stew", title="Beef Stew", icon=FD + "beef_stew", x=3.0, y=-1.0,
            description=["Raw beef, a carrot and a potato in the pot, with bowls in the side slot. Meals fill you up for much longer than plain food."],
            tasks=[item(FD + "beef_stew", 4)], rewards=[xp(100)],
        ),
        Quest(
            slug="egg_sandwich", title="Breakfast", icon=FD + "egg_sandwich", x=3.0, y=1.0,
            description=["Cook eggs in a furnace, smoker or campfire, then put two fried eggs and bread together."],
            tasks=[item(FD + "egg_sandwich", 2)], rewards=[xp(100)],
        ),
        Quest(
            slug="new_crops", title="New Crops", icon=FD + "tomato", x=4.5, y=0.0,
            description=[
                "Cabbage, tomato, onion and rice. They start out as wild plants that only grow in places nobody had visited before Farmer's Delight was added, so explore somewhere new.",
                "Zombies sometimes drop onions, and villages can have seeds in their chests. Rice grows in shallow water.",
            ],
            tasks=[item(FD + "cabbage"), item(FD + "tomato"), item(FD + "onion"), item(FD + "rice")], rewards=[give("minecraft:bone_meal", 16)],
        ),
        Quest(
            slug="cookbook", title="A Cookbook", icon=CFB + "recipe_book", x=0.0, y=2.5,
            description=["Cooking for Blockheads turns your kitchen into one big crafting table. Start by smelting a book: it becomes a cookbook that lists recipes."],
            tasks=[item(CFB + "recipe_book")], rewards=[xp(50)],
        ),
        Quest(
            slug="cooking_table", title="Cooking Table", icon=CFB + "cooking_table", x=1.5, y=2.5,
            description=[
                "A Cooking Table shows every dish you can make from what's in its connected kitchen, and makes it in one click.",
                "Its recipe needs the Crafting Book: the cookbook with a crafting table and diamonds.",
            ],
            tasks=[item(CFB + "cooking_table")], rewards=[xp(150)],
        ),
        Quest(
            slug="kitchen_blocks", title="Fitted Kitchen", icon=CFB + "counter", x=3.0, y=2.5,
            description=[
                "Counters, cabinets and fridges hold ingredients. Ovens cook, and a Sink gives endless water. Put them next to each other and the Cooking Table uses all of them.",
            ],
            tasks=[item(CFB + "counter", 2), item(CFB + "sink")], rewards=[xp(150)],
        ),
        Quest(
            slug="wireless_pot", title="Pot on the Network", icon="refineddelight:wireless_cooking_pot", x=4.5, y=2.5,
            description=[
                "The Wireless Cooking Pot pulls ingredients from your Refined Storage network. Sneak + right-click any network block with it to link it, and keep it within range of a Wireless Transmitter.",
                "It still needs heat underneath and a little power for network access.",
            ],
            tasks=[item("refineddelight:wireless_cooking_pot")], rewards=[xp(250)],
        ),
        Quest(
            slug="master_chef", title="Master Chef", icon=CFB + "cooking_table", x=6.5, y=1.25,
            shape="gear", size=1.5,
            description=["A kitchen and a garden to feed it. Look at your Cooking Table and a Cooking Pot, and at each of the new crops growing."],
            tasks=[observe(CFB + "cooking_table"), observe(FD + "cooking_pot"), observe(FD + "cabbages"), observe(FD + "tomatoes"),
                   observe(FD + "onions"), observe(FD + "rice")],
            rewards=[give("minecraft:diamond", 4), xp(500)],
        ),
    ],
)
