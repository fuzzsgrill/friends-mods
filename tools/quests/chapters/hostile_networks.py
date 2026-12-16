from model import Chapter, Quest, give, item, observe, xp

HNN = "hostilenetworks:"

CHAPTER = Chapter(
    slug="hostile_networks", title="Hostile Neural Networks", group="departments", icon=HNN + "deep_learner", order=9,
    quests=[
        Quest(
            slug="deep_learner", title="Deep Learner", icon=HNN + "deep_learner", x=0.0, y=0.0,
            description=[
                "Teach a computer to fight monsters, then let it make their drops for you. No mob farm needed.",
                "The Deep Learner holds your Data Models and trains them while you fight. Carry it, or put it in its Curios slot.",
            ],
            tasks=[item(HNN + "deep_learner")], rewards=[xp(100)],
        ),
        Quest(
            slug="framework", title="Pick a Monster", icon=HNN + "blank_data_model", x=1.5, y=0.0,
            description=[
                "Craft a Model Framework and right-click a mob with it. It becomes a Data Model for that mob.",
                "Zombies are a good first pick: their drops include iron, carrots and potatoes. Most normal Minecraft mobs work, and any of them counts here.",
            ],
            tasks=[item(HNN + "data_model")], rewards=[xp(100)],
        ),
        Quest(
            slug="matrix", title="Training Day", icon=HNN + "prediction_matrix", x=3.0, y=-1.0,
            description=[
                "Put the model in your Deep Learner and kill 6 of that mob. That takes it from Faulty to Basic, good enough for the machines.",
                "While you're at it, craft Prediction Matrices. Every simulation uses one.",
            ],
            tasks=[item(HNN + "prediction_matrix", 16)], rewards=[give("minecraft:clay_ball", 16)],
        ),
        Quest(
            slug="sim_chamber", title="Simulation Chamber", icon=HNN + "sim_chamber", x=3.0, y=1.0,
            description=[
                "Give a Simulation Chamber FE, a Basic or better model and Prediction Matrices, and it runs the fights for you.",
                "In Training mode the model gets smarter but makes nothing. In Inference mode it makes predictions.",
            ],
            tasks=[item(HNN + "sim_chamber")], rewards=[xp(200)],
        ),
        Quest(
            slug="predictions", title="I Predict...", icon=HNN + "overworld_prediction", x=4.5, y=0.0,
            description=[
                "Every simulation gives a Generalized Prediction, which crafts into simple materials from that dimension.",
                "Sometimes you also get a prediction for the mob itself. A better trained model gets them more often.",
            ],
            tasks=[item(HNN + "overworld_prediction", 8)], rewards=[give(HNN + "prediction_matrix", 8)],
        ),
        Quest(
            slug="loot_fabricator", title="Loot Fabricator", icon=HNN + "loot_fabricator", x=6.0, y=0.0,
            description=["The Loot Fabricator turns mob predictions into real drops, and you choose which one. It needs FE, and a netherite ingot to craft."],
            tasks=[item(HNN + "loot_fabricator")], rewards=[xp(300)],
        ),
        Quest(
            slug="monster_factory", title="Monster Factory", icon="minecraft:zombie_head", x=8.0, y=0.0,
            shape="gear", size=1.5,
            description=["Drops on tap, not a monster in sight. Look at your Simulation Chamber and your Loot Fabricator, and bring predictions from the Overworld and the Nether."],
            tasks=[observe(HNN + "sim_chamber"), observe(HNN + "loot_fabricator"), item(HNN + "overworld_prediction", 32),
                   item(HNN + "nether_prediction", 32)],
            rewards=[give("minecraft:diamond", 4), xp(500)],
        ),
    ],
)
