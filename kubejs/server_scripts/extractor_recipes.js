// XyCraft's Extractor has no recipes for ores. This lets it pull Prosperity Shards from a Prosperity Ore
// block that has water beside it (N/S/E/W; the Extractor ignores water above or below the ore). The ore is not used up. 1200 ticks = 60 seconds per shard.

const PROSPERITY_TICKS = 1200

ServerEvents.recipes(event => {
  ['prosperity_ore', 'deepslate_prosperity_ore'].forEach(ore => {
    event.custom({
      type: 'xycraft_machines:extractor',
      target: { predicate_type: 'xycraft_core:block_rule', block: 'mysticalagriculture:' + ore },
      adjacent: [{ predicate_type: 'xycraft_core:fluid_tag_rule', tag: 'minecraft:water' }],
      output: { id: 'mysticalagriculture:prosperity_shard', count: 1 },
      ticks: PROSPERITY_TICKS
    }).id('friends:extractor/' + ore)
  })
})
