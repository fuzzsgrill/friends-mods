# Mods for Friends: Player Guide

Everything you need to get into the server, on a Mac or Windows PC. It takes about 10
minutes the first time. After that, you just press Launch: the pack updates itself.

| | |
|---|---|
| **Server address** | `friendsminecraft.fuzzsgrill.com:14192` |
| **Minecraft** | Java Edition 1.21.1 |
| **Mod loader** | NeoForge 21.1.268 |
| **Launcher** | Prism Launcher |
| **Pack URL** (manual setup only) | `https://raw.githubusercontent.com/fuzzsgrill/friends-mods/main/pack.toml` |

> **Before you start**
> - You need to own **Minecraft: Java Edition** (the Microsoft account you play with).
> - The server is invite-only. Send fuzz your exact Minecraft username so it can be
>   added to the whitelist, or you'll be told you're not whitelisted.

---

## 1. Install Prism Launcher

Prism Launcher is a free Minecraft launcher that handles mods properly. Download it from
**https://prismlauncher.org/download/**.

### Mac

1. On the download page, choose **macOS** and download the `.dmg`.
2. Open the `.dmg` and drag **Prism Launcher** into **Applications**.
3. Open it from Applications. If macOS says it can't be opened, go to
   **System Settings → Privacy & Security**, scroll down, and click **Open Anyway**.

### Windows

1. On the download page, choose **Windows**, then pick the installer for your PC:
   - **Most PCs (Intel or AMD):** the regular **Setup** installer (`...-Windows-MSVC-Setup-....exe`).
   - **Snapdragon / ARM laptops** (for example Surface or other Copilot+ PCs with a
     Snapdragon X chip): the **arm64 Setup** installer (`...-Windows-MSVC-arm64-Setup-....exe`).
     Not sure? Open **Settings → System → About** and look at "System type".
2. Run the installer. If Windows shows "Windows protected your PC", click
   **More info → Run anyway**.
3. Open Prism Launcher.

### First run (both)

Prism walks you through a short setup. The defaults are fine. If it asks about Java, let
it **download Java automatically**. Minecraft 1.21.1 needs Java 21, and Prism picks the
right one.

---

## 2. Sign in

1. In Prism, click **Accounts** (top right) → **Manage Accounts** → **Add Microsoft**.
2. A code appears. Open the link it shows, enter the code, and sign in with the
   Microsoft account you play Minecraft with.
3. Back in Prism, your account should be listed. Close the window.

---

## 3. Import the pack

The pack comes as a ready-made Prism instance zip with NeoForge, the auto-updater and
memory already set up.

1. In Prism, click **Add Instance** (top left) and choose **Import** on the left.
2. Paste this link into the box:

   ```
   https://raw.githubusercontent.com/fuzzsgrill/friends-mods/main/dist/Mods-for-Friends.zip
   ```

3. Click **OK**. **Mods for Friends** appears in your library.

> **Prefer to download the file?** Get it here:
> **https://github.com/fuzzsgrill/friends-mods/raw/main/dist/Mods-for-Friends.zip**,
> then in **Import** click **Browse** and pick it (or drag the zip onto the Prism window).
> **Mac + Safari:** Safari unzips downloads by itself, and Prism needs the `.zip`. Paste
> the link instead, or download with a different browser.

---

## 4. Memory (optional)

The pack is set to **6 GB**, which suits a computer with 16 GB of RAM. If yours has
**32 GB or more**, you can give it **8 GB**:

1. **Right-click** the instance → **Edit** → **Settings** → **Java** tab.
2. Set **Maximum memory allocation** to **8192 MiB**.

More than 8 GB doesn't help this pack.

---

## 5. Launch and join

1. Select the instance and click **Launch**.
2. The first time, a small **packwiz installer** window appears and downloads about 80
   mods. Give it a few minutes. Minecraft then starts. The first start is slow too;
   that's normal.
3. Click **Multiplayer** → **Add Server**:
   - **Server Name:** `Mods for Friends`
   - **Server Address:** `friendsminecraft.fuzzsgrill.com:14192`

   The `:14192` at the end matters: without it you can't connect.
4. Click **Done**, then double-click the server to join.

---

## Updates

You don't have to do anything. Every time you click Launch, the updater checks the pack
and downloads only what changed. If the server ever says your mods don't match, close
Minecraft and launch again from Prism.

---

## Your first hour

Open the **quest book** first: click the quest icon in the top-left of your inventory
screen. Its **Start Here** chapter walks through everything below in-game. The quests
are optional; things you've already done still count. Each big mod has its own chapter too, such as
**Mystical Agriculture** and **Just Dire Things**.

| What | How |
|---|---|
| **Quest book** | Quest icon in the top-left of your inventory screen |
| **Look up any recipe** (JEI) | Hover over an item: **R** shows how to make it, **U** shows what it's used in |
| **What am I looking at?** (Jade) | Shown at the top of the screen, including which mod it's from |
| **Set your home** | Stand there and type `/sethome` (one home per player; setting it again moves it) |
| **Go home** | `/home`, from anywhere, even another dimension |
| **Get back to your grave** | `/back` takes you to your newest grave. It only works while the grave is still there |
| **Fast travel** | Waystones: find one in a village or craft one, activate it, and teleport between them |
| **Minimap and waypoints** | Xaero's Minimap is in the corner. **New waypoint** is bound to **B** (see the note below) |
| **Backpack** | Craft a Sophisticated Backpack. **B** opens it while you wear it |
| **Accessory slots** (Curios) | Curios button in your inventory. Your backpack can go in the back slot |
| **Mute an annoying sound** | Extreme Sound Muffler button in your inventory, then pick a recent sound. Only you hear the change |
| **Died?** | Your items are in a grave where you fell. You get an Obituary item with the coordinates. Only you (or a server admin) can open your grave |
| **Skip the night away from home** | Sleep in a Comforts sleeping bag. It doesn't move your spawn point |
| **Grow crops faster** | Stand next to them and crouch up and down quickly. Yes, really |
| **Shaders** (nicer graphics) | Press **O** to pick a shader pack, **K** to turn shaders on or off. They're off until you pick one |
| **Find or fix a key** | **Options → Controls → Key Binds** has a search box and a button that shows only clashing keys |
| **Play with friends** | Form a party to share quest progress: `/ftbteams party create <name>`, then `/ftbteams party invite <player>` |

> **The B key:** Xaero's Minimap ("New Waypoint") and Sophisticated Backpacks ("Open
> Backpack") both start on **B**. Go to **Options → Controls → Key Binds** and move one
> of them to a free key. Keys that clash show in red.

---

## Easy early materials

FTB Stuff & Things lets you get ores without finding a cave first:

1. Craft a **Stone Hammer** (cobblestone and sticks). Breaking blocks with it crushes them:
   cobblestone → gravel → dirt → sand → dust.
2. Craft a wooden **Sluice** and a **Cloth Mesh** (string and sticks). Place the sluice, put the mesh in
   and fill it with water.
3. Put in gravel, sand or dust. Each one has a chance to give you something:

| Put in | You can get |
|---|---|
| Gravel | Coal, raw iron, raw copper, raw zinc |
| Sand | Redstone, raw gold, tin, osmium, lead |
| Dust | Lapis, quartz, and rarely diamond (needs a Gold Mesh or better) |

Better meshes give more. Wooden sluices are filled by hand; better sluices can be automated. A **Stone Crook**
gets string, saplings and apples from leaves, and string and seeds from short grass. Look any of these up in
the recipe viewer for the exact chances.

---

## Farming Prosperity Shards

Mystical Agriculture has no prosperity crop, but XyCraft's **Extractor** can make the shards:

1. Mine a **Prosperity Ore** block with Silk Touch (below Y 24).
2. Craft an **Extractor**. Its aluminum and kivi come from ores below Y 60.
3. Place the ore with water next to one of its sides (water under or over it does not count), the Extractor against the ore, and a chest behind the Extractor.

It makes 1 shard a minute and never uses up the ore. All of these ores are only in land nobody had visited
before they were added, so explore somewhere new.

---

## Cobblestone generators

Craft a **Stone Cobble Generator**: cobblestone in the corners and sides, with a water bucket, glass and a lava
bucket across the middle (JEI shows it). Place it with a chest on top and it fills the chest by itself, no power
needed.

| Generator | Cobblestone |
|---|---|
| Stone | about 1 a second |
| Iron | about 8 a second |
| Gold | about 16 a second |
| Diamond, Netherite | faster still |

---

## Bonsai pots

Grow trees in a pot and get the wood without chopping:

1. Craft a **Bonsai Pot** from 5 bricks, in a U shape.
2. Right-click it with **dirt**, then with a **sapling**.
3. Open the pot and put an **axe** in the tool slot. Without one the tree grows but is never cut.
4. Put a **hopper** underneath, leading to a chest.

An oak is cut about every 10 seconds. The axe slowly wears out. A redstone signal stops the pot. Trees from
Oh The Biomes We've Gone work too.

---

## Handy blocks and slots

| What | How |
|---|---|
| **Mega Torch** | Stops hostile mobs spawning within 64 blocks in every direction. Mobs already there, and mob spawners, are not affected. Grizzly bears count as hostile |
| **Elevator** | Put two of the same colour straight above each other. **Jump** to go up, **sneak** to go down. 8 wool around an ender pearl |
| **Crafting table on a stick** | A crafting table beside or above a stick. Use it in your hand, or put it in its Curios slot and press **V** |
| **Portable or wireless grid** (Refined Storage) | Has its own two Curios slots |
| **Deep Learner** (Hostile Neural Networks) | Holds your Data Models and trains them while you kill mobs. Has its own Curios slot |
| **Botany Pot** | Grows a crop in one block. Put in soil, then a seed. A **Hopper Botany Pot** harvests itself and drops into a chest or hopper below. Mystical Agriculture seeds need essence farmland of their own tier or better as the soil |
| **Chipped** benches | Thousands of looks for ordinary blocks. Each bench handles one kind: Mason Table for stone, Carpenters Table for wood, Glassblower for glass |
| **Immersive Engineering** | Start with the Engineer's Manual: a book and a lever. Its silver and nickel ores are only in land nobody had visited before 17 December 2026 |
| **Duplicate ores** | Some metals have two kinds of ore, like lead, uranium and aluminum. Mine either: they drop the same thing, and every recipe treats them the same |
| **Flux Networks** | Wireless power. A **Flux Plug** takes power in, a **Flux Point** gives it out, anywhere, even in another dimension. Link them to the same network in their menu. Flux Dust comes from redstone, obsidian and bedrock (JEI shows how) |
| **Farmer's Delight** | Cooking Pot (over a campfire or other heat), Cutting Board and new crops. Create: Central Kitchen lets Create machines do the cooking, and Refined Delight connects it to Refined Storage |
| **Cooking for Blockheads** | A Cooking Table shows every dish you can make from what's in nearby kitchen blocks and fridges |
| **Chests in Refined Storage** | Put an **External Storage** on a chest (or a barrel, drawer, Iron Chests chest or Sophisticated Storage chest) and connect it to the network with cable. The items stay in the real chest, so you can still open it, and the grid sees and uses them too. Its menu lets a chest take only certain items and have higher priority than disks, so the network fills your chests first |
| **Bigger chests** | **Iron Chests:** iron, gold, diamond and more, each bigger than the last; upgrade a placed chest with an upgrade item. **Sophisticated Storage:** chests and barrels with a sort button and upgrade slots, like the backpacks |
| **Modular Routers** | One small block that moves items, fluids and power, depending on the modules you put in it: pull from a chest, send to another, break or place blocks, and more. Upgrades make it faster |
| **Ender IO** | Machines powered by FE. The **Alloy Smelter** makes alloys like Electrical Steel and Energetic Alloy (it also works as a furnace). Conduits carry items, fluids and power in one block |
| **Oritech** | A big tech mod with animated machines: pulverizer, foundry (alloys), laser drills, and more. It adds nickel and platinum ore; platinum only comes from Oritech, and old areas get it through Retrogen |
| **Lilypad of Fertility** | From Reliquary. Place it on water among your crops and everything nearby grows faster; the closer, the faster, and several lilypads stack. Made from a lily pad and 3 Fertile Essence (rib bone, catalyzing gland, slime pearl and green dye, all mob drops) |
| **Farming for Blockheads fertilizers** | Red Fertilizer speeds up growth, Green gives more crops, Yellow stops trampling. Use them on farmland. The Market block sells seeds and saplings for emeralds |
| **Mob Grinding Utils** | Parts for mob farms: Fans push mobs along, Spikes and the Mob Masher kill them, the Absorption Hopper picks up drops and XP, and the XP can be stored as a fluid in a tank |
| **Right-click harvest** | Right-click a fully grown crop to pick it; it replants itself. From FTB Ultimine |
| **Ultimine** | Hold the **`** key (top left, under Esc) while mining to break up to 64 matching blocks at once, like a whole ore vein or tree. You need a tool in your hand, and it costs hunger. Hold it while right-clicking crops to harvest a whole field, or with a hoe, axe or shovel to till, strip or make paths in bulk. Sneak while holding it to pick a shape |
| **Pipez** | Simple pipes for items, fluids, power and gas, plus a Universal Pipe for all of them. Pipes do nothing until you sneak + right-click the side touching a chest or machine with the Pipez Wrench to make it pull. Upgrades make them faster and add filters |

If a key does nothing, look for a clash in **Options → Controls → Key Binds**.

---

## Shaders

Shaders are optional and need a decent graphics card. Press **O** in-game, click a pack, then **Apply**.

| Pack | Good for |
|---|---|
| **MakeUp - Ultra Fast** | Laptops and slower computers. Start here if you're not sure |
| **Complementary Reimagined** | Keeps the Minecraft look, with better light and water |
| **BSL** | Softer, more cinematic look |

Create machines can run slower with shaders on. If the game stutters, press **K** to turn them off.

---

## If the game lags

1. Press **K** to turn shaders off.
2. Set **Render Distance** to 8 in Video Settings.

Farms and machines pause when nobody is within about 110 blocks of them. That keeps the server fast.

---

## Troubleshooting

**"You are not whitelisted on this server"**: send fuzz your exact Minecraft username.

**Can't connect / "Connection refused" / it times out**: check the address ends in
`:14192`. If it still fails, the server may be restarting; try again in a few minutes.

**The game says mods are missing, or the server says your mods don't match**: close
Minecraft and launch again from Prism so the updater runs. If that doesn't fix it,
delete the instance and import it again (step 3). If you set it up by hand, the `.jar` must be
inside the `minecraft` folder and the pre-launch command must be pasted exactly.

**The packwiz installer never appears**: in the instance Settings → Custom commands,
make sure the **Custom commands** box is ticked and the command is in
**Pre-launch command**, not a different box.

**It stutters or runs out of memory**: check step 4. Close other big programs, such as
browsers with lots of tabs.

**Snapdragon / ARM Windows laptop: the game won't start with an OpenGL error**: update
your graphics driver through Windows Update, and install Microsoft's **"OpenCL,
OpenGL, and Vulkan Compatibility Pack"** from the Microsoft Store. If it still fails,
reinstall Prism with the regular (non-arm64) installer.

**Anything else**: in Prism, select the instance → **Edit** → **Minecraft Log**, click
**Upload**, and send fuzz the link.

---

## Manual setup (only if the import doesn't work)

This builds the same instance by hand. Then continue at step 5.

### A. Create the instance

An "instance" is a separate Minecraft install just for this pack.

1. Click **Add Instance** (top left).
2. On the **Custom** tab:
   - **Name:** `Mods for Friends`
   - **Version:** pick **1.21.1** from the list (type `1.21.1` in the filter box to find it).
   - **Mod loader** (bottom of the window): choose **NeoForge**, then pick **21.1.268**
     from the list.
3. Click **OK**. The new instance appears in your library.

> Always start from a **new, empty** instance. Don't reuse an old instance from another
> pack: leftover mods will clash with this one.

### B. Add the auto-updater

This is the part that keeps your mods in sync with the server. You only do it once.

#### B1. Download the updater

Download **packwiz-installer-bootstrap.jar** from:

**https://github.com/packwiz/packwiz-installer-bootstrap/releases/latest**

(click `packwiz-installer-bootstrap.jar` under **Assets**). If your browser warns that the
file "isn't commonly downloaded", choose **Keep**.

#### B2. Put it in the instance folder

1. In Prism, **right-click** the instance → **Folder**. A Finder (Mac) or File Explorer
   (Windows) window opens.
2. Open the folder named **`minecraft`**. On some older setups it's named
   **`.minecraft`** (with a dot). On a Mac, dot folders are hidden: press
   **Cmd + Shift + .** in Finder to show them.
3. Move `packwiz-installer-bootstrap.jar` into that folder.

It should look like this:

```
Mods for Friends/
└── minecraft/
    └── packwiz-installer-bootstrap.jar
```

#### B3. Tell Prism to run it before every launch

1. **Right-click** the instance → **Edit** → **Settings**.
2. Open the **Custom commands** tab and tick the **Custom commands** box.
3. In **Pre-launch command**, paste this exactly (it's the same on Mac and Windows):

   ```
   "$INST_JAVA" -jar packwiz-installer-bootstrap.jar https://raw.githubusercontent.com/fuzzsgrill/friends-mods/main/pack.toml
   ```

### C. Give it enough memory

Still in the instance's **Settings**:

1. Open the **Java** tab and tick the box to override the memory settings.
2. Set **Maximum memory allocation** to:

| Your computer's RAM | Set it to |
|---|---|
| 16 GB | **6144 MiB** (6 GB) |
| 32 GB or more | **8192 MiB** (8 GB) |

More isn't better. Going above 8 GB doesn't help this pack, and leaving memory free
keeps your computer smooth. Close the Settings window when you're done.
