// /sethome and /home for the Set Home mod, which only offers /trigger SetHome and /trigger Home.
// They set the same trigger scores, so the mod does the work and homes set either way are shared.

ServerEvents.commandRegistry(event => {
  const { commands: Commands } = event

  const trigger = (player, objective) =>
    player.server.runCommandSilent(`scoreboard players set ${player.scoreboardName} ${objective} 1`)

  const hasHome = player => {
    const board = player.server.scoreboard
    const dimension = board.getObjective('SetHomeDimension')
    return dimension != null && board.getPlayerScoreInfo(player, dimension) != null
  }

  event.register(Commands.literal('sethome').executes(ctx => {
    trigger(ctx.source.playerOrException, 'SetHome')
    return 1
  }))

  event.register(Commands.literal('home').executes(ctx => {
    const player = ctx.source.playerOrException
    if (!hasHome(player)) {
      player.tell(Text.red('You have no home yet. Stand where you want it and type /sethome.'))
      return 0
    }
    trigger(player, 'Home')
    return 1
  }))
})
