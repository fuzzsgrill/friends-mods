// Works around a Minecraft 1.21.1 bug (MC-275057, MC-275411): a pet that teleports to its owner from far
// away can turn invisible, though you still hear it, until you rejoin. When a pet jumps further than it
// could walk, this makes every client forget it and receive it again. The pet itself is not touched.

const TamableAnimal = Java.loadClass('net.minecraft.world.entity.TamableAnimal')
const PET_CHECK_TICKS = 10
const PET_JUMP_BLOCKS = 20     // further than any pet can move between two checks
const PET_RESEND_AFTER = [5, 60] // ticks; the second is for players whose chunks load slowly

let petSpots = {}

const resendPet = pet => {
  if (pet.isRemoved() || !pet.isAlive()) return
  let chunks = pet.level.getChunkSource()
  chunks.removeEntity(pet)
  chunks.addEntity(pet)
}

ServerEvents.tick(event => {
  let server = event.server
  if (server.tickCount % PET_CHECK_TICKS != 0) return
  let now = {}
  server.getAllLevels().forEach(level => {
    level.getEntities().forEach(e => {
      if (!(e instanceof TamableAnimal) || !e.isTame()) return
      let id = String(e.uuid)
      let spot = { world: String(level.dimension), x: e.x, y: e.y, z: e.z }
      let last = petSpots[id]
      now[id] = spot
      if (!last) return
      let dx = spot.x - last.x, dy = spot.y - last.y, dz = spot.z - last.z
      if (last.world != spot.world || dx * dx + dy * dy + dz * dz > PET_JUMP_BLOCKS * PET_JUMP_BLOCKS) {
        console.info('Pet teleported, resending to players: ' + e.type + ' at ' + Math.round(e.x) + ' ' + Math.round(e.y) + ' ' + Math.round(e.z))
        PET_RESEND_AFTER.forEach(t => server.scheduleInTicks(t, () => resendPet(e)))
      }
    })
  })
  petSpots = now
})
