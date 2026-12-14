// /back takes a player to their newest grave that still holds their things.
// It uses the gravestone mod's own death records, so it only works while a grave is there:
// it can't be used as a free teleport, or to reach someone else's grave.

const DeathManager = Java.loadClass('de.maxhenkel.gravestone.corelib.death.DeathManager')
const GraveTile = Java.loadClass('de.maxhenkel.gravestone.tileentity.GraveStoneTileEntity')
const GravePos = Java.loadClass('net.minecraft.core.BlockPos')
const MAX_DEATHS_CHECKED = 10
// Spelled out because KubeJS adds a second teleportTo and can't tell them apart.
const TELEPORT = 'teleportTo(net.minecraft.server.level.ServerLevel,double,double,double,float,float)'

ServerEvents.commandRegistry(event => {
  const { commands: Commands } = event

  let levelOf = (server, death) => {
    let found = null
    server.getAllLevels().forEach(l => {
      if (String(l.dimension) == String(death.getDimension())) found = l
    })
    return found
  }

  // The mod puts the grave where you died, or in the first free space above that.
  let findGrave = (level, death) => {
    let at = death.getBlockPos()
    let top = level.getMaxBuildHeight()
    for (let y = Math.max(at.getY(), level.getMinBuildHeight()); y < top; y++) {
      let pos = new GravePos(at.getX(), y, at.getZ())
      let tile = level.getBlockEntity(pos)
      if (tile instanceof GraveTile && String(tile.getDeath().getId()) == String(death.getId())) return pos
    }
    return null
  }

  let open = (level, pos) => {
    let state = level.getBlockState(pos)
    return state.getCollisionShape(level, pos).isEmpty() && state.getFluidState().isEmpty() && String(state).indexOf('fire') < 0
  }

  // Beside the grave if there is room to stand, otherwise on top of it.
  let standingSpot = (level, grave) => {
    for (let side of [[0, 1], [1, 0], [0, -1], [-1, 0], [1, 1], [1, -1], [-1, 1], [-1, -1]]) {
      let feet = grave.offset(side[0], 0, side[1])
      if (open(level, feet) && open(level, feet.above()) && !open(level, feet.below()) &&
          level.getBlockState(feet.below()).getFluidState().isEmpty()) return feet
    }
    return grave.above()
  }

  event.register(Commands.literal('back').executes(ctx => {
    let player = ctx.source.playerOrException
    let deaths = []
    // Not getDeaths(player): that version of it calls itself forever (gravestone 1.0.40).
    DeathManager.getDeaths(player.serverLevel(), player.uuid).forEach(d => { deaths.push(d) })
    deaths.sort((a, b) => Number(b.getTimestamp()) - Number(a.getTimestamp()))

    for (let death of deaths.slice(0, MAX_DEATHS_CHECKED)) {
      let level = levelOf(player.server, death)
      let grave = level == null ? null : findGrave(level, death)
      if (grave == null) continue
      let spot = standingSpot(level, grave)
      player[TELEPORT](level, spot.getX() + 0.5, spot.getY(), spot.getZ() + 0.5, player.yaw, player.pitch)
      player.tell(Text.yellow('Back at your grave. Break it to get your things.'))
      return 1
    }
    player.tell(Text.red('You have no grave to go back to.'))
    return 0
  }))
})
