from model import Chapter, Quest, give, item, observe, xp

P = "powah:"
MG = "mekanismgenerators:"

CHAPTER = Chapter(
    slug="power", title="Power", group="departments", icon=P + "energy_cell_nitro", order=2,
    quests=[
        Quest(
            slug="sunshine", title="Free Sunshine", icon=MG + "solar_generator", x=0.0, y=0.0,
            description=[
                "Machines from Mekanism, Powah, Refined Storage and PneumaticCraft can all run on FE. Generators make it, cells store it, cables move it.",
                "Start simple: a Solar Generator makes a trickle of FE all day, for free.",
            ],
            tasks=[item(MG + "solar_generator")], rewards=[xp(50)],
        ),
        Quest(
            slug="energizing", title="Energizing", icon=P + "energizing_orb", x=1.5, y=0.0,
            description=["Powah's progression runs through the Energizing Orb. Place Energizing Rods near it and send power into the rods. The orb itself needs no power."],
            tasks=[item(P + "energizing_orb"), item(P + "energizing_rod_basic", 2)], rewards=[xp(100)],
        ),
        Quest(
            slug="tier_up", title="Tier Up", icon=P + "energy_cell_hardened", x=3.0, y=0.0,
            description=["Powah's tiers go starter, basic, hardened, blazing, niotic, spirited, nitro. Reach hardened storage."],
            tasks=[item(P + "energy_cell_hardened")], rewards=[give(P + "dielectric_paste", 16)],
        ),
        Quest(
            slug="thermo", title="Thermo", icon=P + "thermo_generator_basic", x=1.5, y=-1.5,
            description=["A Thermo Generator makes power from something hot underneath it, like lava or magma. It also needs a coolant such as water."],
            tasks=[item(P + "thermo_generator_basic")], rewards=[xp(100)],
        ),
        Quest(
            slug="reactor", title="Reactor", icon=P + "reactor_basic", x=3.0, y=-1.5,
            description=["Powah's Reactor is a multiblock built from 36 reactor blocks; place one and it shows where the rest go. It burns uraninite and slows down as it heats up, so keep it cool."],
            tasks=[item(P + "reactor_basic", 36), item(P + "uraninite", 16)], rewards=[xp(150)],
        ),
        Quest(
            slug="blazing", title="Blazing", icon=P + "crystal_blazing", x=4.5, y=0.0,
            description=["Blazing crystals unlock Powah's middle tiers. Energize a blaze rod to make one."],
            tasks=[item(P + "crystal_blazing", 8)], rewards=[xp(150)],
        ),
        Quest(
            slug="wind", title="Up High", icon=MG + "wind_generator", x=0.0, y=1.5,
            description=["Mekanism's Wind Generator makes more power the higher you build it."],
            tasks=[item(MG + "wind_generator")], rewards=[xp(100)],
        ),
        Quest(
            slug="gas_burner", title="Gas Burner", icon=MG + "gas_burning_generator", x=1.5, y=1.5,
            description=["The Gas-Burning Generator turns burnable gases like ethylene or hydrogen into steady power."],
            tasks=[item(MG + "gas_burning_generator")], rewards=[xp(150)],
        ),
        Quest(
            slug="turbine", title="Turbine Hall", icon=MG + "turbine_casing", x=3.0, y=1.5,
            description=["An Industrial Turbine turns steam into a lot of power. Build its casing, rotors and coil."],
            tasks=[item(MG + "turbine_casing", 16), item(MG + "turbine_rotor", 4), item(MG + "electromagnetic_coil")],
            rewards=[xp(200)],
        ),
        Quest(
            slug="fission", title="Fission", icon=MG + "fission_reactor_casing", x=4.5, y=1.5,
            description=["Mekanism's Fission Reactor makes huge heat for steam. It can melt down, so read up before you turn it on, and keep it fed with coolant."],
            tasks=[item(MG + "fission_reactor_casing", 16), item(MG + "fission_fuel_assembly"), item(MG + "control_rod_assembly")],
            rewards=[xp(250)],
        ),
        Quest(
            slug="nitro", title="Nitro", icon=P + "energy_cell_nitro", x=6.5, y=-0.75,
            shape="gear", size=1.5,
            description=["Top-tier Powah: a Nitro Energy Cell. Every tier before it had to be built to get here."],
            tasks=[item(P + "energy_cell_nitro")], rewards=[give("minecraft:diamond", 4), xp(500)],
        ),
        Quest(
            slug="fusion", title="Fusion", icon=MG + "fusion_reactor_controller", x=6.5, y=1.5,
            shape="gear", size=1.5,
            description=["The Fusion Reactor Controller: the heart of Mekanism's end-game power."],
            tasks=[item(MG + "fusion_reactor_controller")], rewards=[give("minecraft:diamond", 4), xp(500)],
        ),
        Quest(
            slug="flux_dust", title="Flux Dust", icon="fluxnetworks:flux_dust", x=0.0, y=3.25,
            description=[
                "Flux Networks sends power without cables. It all starts with Flux Dust.",
                "Down at bedrock, leave one empty block above the bedrock and put obsidian on top. Drop redstone into the gap, then hit the obsidian. Later, a Flux Block can stand in for the bedrock.",
            ],
            tasks=[item("fluxnetworks:flux_dust", 32)], rewards=[xp(150)],
        ),
        Quest(
            slug="flux_network", title="Power Without Wires", icon="fluxnetworks:flux_point", x=1.5, y=3.25,
            description=[
                "A Flux Plug takes power in from whatever it touches, and a Flux Point gives it out, anywhere, even in another dimension.",
                "Open either one, make a network, and put both on the same network. Look at your Flux Point to finish.",
            ],
            tasks=[item("fluxnetworks:flux_plug"), observe("fluxnetworks:flux_point")], rewards=[xp(250)],
        ),
        Quest(
            slug="flux_storage", title="Power in the Bank", icon="fluxnetworks:basic_flux_storage", x=3.0, y=3.25,
            description=["Flux Storage holds spare power for the whole network, so nothing goes to waste overnight."],
            tasks=[item("fluxnetworks:basic_flux_storage")], rewards=[xp(200)],
        ),
    ],
)
