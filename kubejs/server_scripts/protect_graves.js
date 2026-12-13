// Stops machines from robbing graves. The gravestone mod only checks the owner when a player breaks
// a grave by hand; everything here closes the ways around that.

const GRAVE = 'gravestone:gravestone'
const GraveUtils = Java.loadClass('de.maxhenkel.gravestone.GraveUtils')

// Machines that ask permission first, acting as their owner (Mekanism laser and digital miner,
// Refined Storage destructor, Just Dire Things block breaker). Uses the gravestone mod's own rule,
// so "only_owners_can_break" in config/gravestone-server.toml and the op exception still apply.
BlockEvents.broken(GRAVE, event => {
  if (!GraveUtils.canBreakGrave(event.level, event.player, event.block.pos)) {
    event.cancel()
  }
})

// Machines that never ask: tell each mod to leave graves alone.
ServerEvents.tags('block', event => {
  event.add('create:non_breakable', GRAVE)           // drills
  event.add('create:non_movable', GRAVE)             // contraptions carrying the grave away
  event.add('c:relocation_not_supported', GRAVE)     // Mekanism cardboard box, JDT block swapper
  event.add('mekanism:miner_blacklist', GRAVE)       // digital miner
  event.add('justdirethings:swapper_deny', GRAVE)    // JDT block swapper
})
