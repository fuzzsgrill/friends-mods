from model import Chapter, Quest, checkmark, give, item, xp

CHAPTER = Chapter(
    slug="welcome", title="Welcome", group="start_here", icon="ftbquests:book", order=0,
    quests=[
        Quest(
            slug="read_me", title="Read Me First", icon="ftbquests:book", x=0.0, y=0.0,
            description=[
                "This book is optional. Play however you like: quests check what you have when you open them, so things you did on your own still count.",
                "Start Here covers the basics. Departments go deeper into each big mod, starting easy and ending with a real build. Friendly Rivalry has big goals for the whole group.",
            ],
            tasks=[checkmark()], rewards=[xp(50)],
        ),
        Quest(
            slug="call_your_crew", title="Call Your Crew", icon="minecraft:player_head", x=1.5, y=-1.0,
            description=[
                "Playing together? Form a party to share quest progress: /ftbteams party create <name>, then /ftbteams party invite <player>.",
                "Without a party, your progress is your own.",
            ],
            tasks=[checkmark()], rewards=[xp(50)],
        ),
        Quest(
            slug="home_sweet_home", title="Home Sweet Home", icon="minecraft:red_bed", x=1.5, y=1.0,
            description=[
                "Stand where you want your home and type /sethome. Type /home to go back from anywhere, even another dimension.",
                "You get one home; setting it again moves it.",
            ],
            tasks=[checkmark()], rewards=[xp(50)],
        ),
        Quest(
            slug="look_it_up", title="Look It Up", icon="minecraft:knowledge_book", x=3.0, y=-1.0,
            description=[
                "JEI is your manual. Hover over any item and press R to see how to make it, or U to see what it's used in.",
                "Jade shows what you're looking at in the top of the screen, including what mod it's from.",
            ],
            tasks=[checkmark()], rewards=[xp(50)],
        ),
        Quest(
            slug="find_your_way", title="Find Your Way", icon="minecraft:compass", x=3.0, y=1.0,
            description=[
                "The minimap in the corner is Xaero's Minimap. Its New Waypoint key drops a waypoint where you stand, so you can find your base and your best finds again.",
                "It starts on B, which Sophisticated Backpacks also uses to open your backpack. Move one in Options → Controls → Key Binds (clashing keys show in red).",
            ],
            tasks=[checkmark()], rewards=[xp(50)],
        ),
        Quest(
            slug="quiet_please", title="Quiet, Please", icon="minecraft:note_block", x=4.5, y=-1.0,
            description=[
                "Something too loud? Extreme Sound Muffler can turn down or mute any single sound. Open it from the button in your inventory, then pick sounds you heard recently.",
                "It only changes what you hear, not anyone else.",
            ],
            tasks=[checkmark()], rewards=[xp(50)],
        ),
        Quest(
            slug="get_around", title="Get Around", icon="waystones:waystone", x=4.5, y=1.0,
            description=[
                "Waystones are fast travel. Find one in a village or craft your own, then activate one at every base and teleport between them.",
            ],
            tasks=[item("waystones:waystone")], rewards=[give("waystones:warp_scroll", 2)],
        ),
        Quest(
            slug="back_to_your_grave", title="Back to Your Grave", icon="gravestone:gravestone", x=6.0, y=-1.0,
            description=[
                "Died? Type /back to go straight to your newest grave, even in another dimension. It only works while the grave is still there.",
                "Only you (or a server admin) can open your grave.",
            ],
            tasks=[checkmark()], rewards=[xp(50)],
        ),
        Quest(
            slug="look_around", title="Looking Good", icon="minecraft:spyglass", x=6.0, y=1.0,
            description=[
                "Want nicer graphics? Press O to pick a shader pack and K to turn shaders on or off. They are off until you pick one.",
                "If the game gets slow, press K first, then set Render Distance to 8 in Video Settings.",
            ],
            tasks=[checkmark()], rewards=[xp(50)],
        ),
        Quest(
            slug="stay_close", title="Stay Close", icon="minecraft:clock", x=7.5, y=0.0,
            description=[
                "Farms and machines pause when nobody is within about 110 blocks of them. That keeps the server fast.",
                "Nothing is lost: they carry on when someone comes back. Build the farms you use most near where you spend your time.",
            ],
            tasks=[checkmark()], rewards=[xp(50)],
        ),
    ],
)
